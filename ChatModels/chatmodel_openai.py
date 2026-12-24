from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenAI(model='claude-3.5-sonnet-20241022', temperature=1.5, max_completion_tokens=20)

result = model.invoke("Write a shayari on humans.")

print(result.content)