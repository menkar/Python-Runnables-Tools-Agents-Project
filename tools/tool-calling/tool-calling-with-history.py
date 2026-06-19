from dotenv import load_dotenv
load_dotenv()
from langchain_mistralai import ChatMistralAI
from langchain.tools import tool

from rich import print

#1 creating a tool

# TOOL
@tool
def get_text_length(text: str) -> int:
    """Returns the number of character in a given text"""
    return len(text)

# LLM
llm = ChatMistralAI(model = "mistral-small-2506")

#2 tool binding

llm_with_tool = llm.bind_tools([get_text_length])
result = llm_with_tool.invoke("Returns the number of character in a given text : 'hello how are you' ")

print(result.tool_calls[0])

# final_result = get_text_length.invoke({'text' : 'hello, how are you?'})
final_result = get_text_length.invoke(result.tool_calls[0]) # Getting ToolMessage as response
print(final_result)