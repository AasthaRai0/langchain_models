from langchain_openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

llm = OpenAI(model_name="text-davinci-003", temperature=0.9)

result = llm.invoke("What is the capital of France?")

print(result)