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

# check tool calling
#result = llm.invoke("hello ")
#result2 = llm_with_tool.invoke("hello ")
# result = llm.invoke("Returns the number of character in a given text : 'hello how are you' ")
# result2 = llm_with_tool.invoke("Returns the number of character in a given text : 'hello how are you' ")


# print(result.content)
# print(result)
# print("\n\n")
# print(result2.content)
# print(result2)

# Step 1: LLM decides tool
result = llm_with_tool.invoke("Returns the number of character in a given text : 'hello how are you' ")
#print(result)
print(result.tool_calls[0])

# Step 2-4: Execute tool
if result.tool_calls:
    tool_call = result.tool_calls[0]

tool_name = tool_call["name"]
tool_args = tool_call["args"]


tool_result = get_text_length.invoke(tool_args)

# Step 5: Send back to LLM
final_response = llm_with_tool.invoke(f"The length of text is {tool_result}")

# print(final_response)
print(final_response.content)
