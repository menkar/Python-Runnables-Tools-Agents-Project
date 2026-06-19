
# First step - loading all the libraries
from dotenv import load_dotenv
load_dotenv()

import os
import requests
from langchain_mistralai import ChatMistralAI
from langchain.tools import tool
from langchain_core.messages import HumanMessage, ToolMessage
from tavily import TavilyClient
from rich import print
from langchain.agents import create_agent
from langchain.agents.middleware import wrap_tool_call
from langchain_core.runnables import RunnableLambda

# Now lets create some tools

# Weather tool
@tool
def get_weather(city: str) -> str:
    """Get current weather of a city"""
    api_key = os.getenv("OPEN_WEATHER_API_KEY")
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city},IN&appid={api_key}&units=metric"

    response = requests.get(url)
    data = response.json()

    # print("DEBUG : ", data)

    if str(data.get("cod")) != "200":
        return f"Error: {data.get('message', 'Could not fetch weather')}"
    
    temp = data["main"]["temp"]
    desc = data["weather"][0]["description"]

    return f"Weather in {city} : {desc}, {temp} °C"

# que = get_weather.invoke("Nashik")
# print(que)

# Tavily news tool

tavily_client = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

@tool
def get_news(city: str) -> str:
    """Get latest news about the city"""

    response = tavily_client.search(
        query=f"latest news in {city}",
        search_depth="basic",
        max_results = 3
    )

    results = response.get("results", [])

    if not results:
        return f"No news found for {city}"
    
    news_list = []

    for r in results:
        title = r.get("title", "No title")
        url = r.get("url", "")
        snippet = r.get("content", "")

        news_list.append(
            f"- {title}\n  🔗 {url}\n  📝 {snippet[:100]}..."
        )
    
    return f"Latest news in {city}:\n\n" + "\n\n".join(news_list)

# response = get_news.invoke("Nashik")
# print(response)

# LLM Setup

llm = ChatMistralAI(model = "mistral-small-2506")

SYSTEM_PROMPT = "You are a helpful city assistant."
AGENT_TOOLS = [get_weather, get_news]


# Runnable (LCEL) — input preprocessing

def normalize_user_input(raw_input: str) -> dict:
    """Clean user text and build agent message payload."""
    cleaned = raw_input.strip()
    if not cleaned:
        cleaned = "Hello"

    return {
        "user_text": cleaned,
        "messages": [{"role": "user", "content": cleaned}],
    }


input_runnable = RunnableLambda(normalize_user_input)


# Human in the Loop (Middleware)

def _default_cli_prompt(tool_name: str, tool_call: dict) -> str:
    return input(f"Agent wants to call '{tool_name}'. Approve ? (yes/no) : ")


def create_human_approval_middleware(prompt_fn=_default_cli_prompt):
    """Build approval middleware with a pluggable prompt function."""

    @wrap_tool_call
    def human_approval(request, handler):
        """Ask for human approval before every tool call."""
        tool_name = request.tool_call["name"]
        confirm = prompt_fn(tool_name, request.tool_call)
        if str(confirm).lower() == "no":
            return ToolMessage(
                content="Tool call denied by user.",
                tool_call_id=request.tool_call["id"],
            )
        return handler(request)

    return human_approval


human_approval = create_human_approval_middleware()


def build_city_agent_chain(middleware=None):
    """Build the runnable chain; defaults preserve CLI human-approval behavior."""
    middleware_list = middleware if middleware is not None else [human_approval]

    built_agent = create_agent(
        llm,
        tools=AGENT_TOOLS,
        system_prompt=SYSTEM_PROMPT,
        middleware=middleware_list,
    )

    def run_agent_with_approval(payload: dict) -> dict:
        """Invoke existing agent; human_approval middleware runs on each tool call."""
        result = built_agent.invoke({"messages": payload["messages"]})
        return {
            "user_text": payload["user_text"],
            "agent_result": result,
            "bot_reply": result["messages"][-1].content,
        }

    agent_runnable = RunnableLambda(run_agent_with_approval)
    return input_runnable | agent_runnable


# Agent Loop (default exports — same behavior as before)

agent = create_agent(
    llm,
    tools=AGENT_TOOLS,
    system_prompt=SYSTEM_PROMPT,
    middleware=[human_approval],
)


def run_agent_with_approval(payload: dict) -> dict:
    """Invoke existing agent; human_approval middleware runs on each tool call."""
    result = agent.invoke({"messages": payload["messages"]})
    return {
        "user_text": payload["user_text"],
        "agent_result": result,
        "bot_reply": result["messages"][-1].content,
    }


agent_runnable = RunnableLambda(run_agent_with_approval)
city_agent_chain = input_runnable | agent_runnable


if __name__ == "__main__":
    print("City Agent\n")
    print("Type exit to quit")

    while True:
        user_input = input("You : ")
        if user_input.lower() == "exit":
            break

        result = city_agent_chain.invoke(user_input)

        print("Bot : ", result["bot_reply"])
