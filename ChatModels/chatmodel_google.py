from langchain_openai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

model = ChatGoogleGenerativeAI(model='gemini-1.5-pro', temperature=1.5, max_completion_tokens=20)

result = model.invoke("Write a shayari on humans.")

print(result.content)