from dotenv import load_dotenv
load_dotenv()
from langchain.tools import tool
from langchain_community.tools.tavily_search import TavilySearchResults
search_tool = TavilySearchResults(max_result = 5)

# @tool # decorator for creating tool
# def get_greeting(name: str) -> str: # type hints
#     """Generate a greeting message for a user""" # docstring

#     return f"Hello {name}, Welcome to the AI world"

# result = get_greeting.invoke({"name": "Swapnil"})

# print(result)

print(search_tool.name) # Inbuilt tool name
print(search_tool.description) # Inbuilt tool name descriptor
print(search_tool.args) # Inbuilt tool arguments

