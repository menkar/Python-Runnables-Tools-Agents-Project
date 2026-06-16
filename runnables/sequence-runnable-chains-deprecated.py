from dotenv import load_dotenv

load_dotenv()

from langchain_mistralai import ChatMistralAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain.chains import LLMChains

# 1 - Prompt Template 
prompt = ChatPromptTemplate.from_template(
    "Explain {topic} in simple words"
)

# 2 - Model
model = ChatMistralAI(model = "mistral-small-2506")

# 3 - Output Parser
parser = StrOutputParser()

# step by step manual flow

# Format the prompt
LLMChains(prompt, model, parser)
