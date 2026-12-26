from dotenv import load_dotenv
from typing import Optional, Literal
from pydantic import BaseModel, Field
from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint

load_dotenv()

llm = HuggingFaceEndpoint(
    repo_id="TinyLlama/TinyLlama-1.1B-Chat-v1.0",
    task="text-generation"
)

model = ChatHuggingFace(llm=llm)

# schema
class Review(BaseModel):

    key_themes: list[str] = Field(description="Write down all the key themes discussed in the review in a list")
    summary: str = Field(description="A brief summary of the review")
    sentiment: Literal["pos", "neg"] = Field(description="Return sentiment of the review either negative, positive or neutral")
    pros: Optional[list[str]] = Field(default=None, description="Write down all the pros inside a list")
    cons: Optional[list[str]] = Field(default=None, description="Write down all the cons inside a list")
    name: Optional[str] = Field(default=None, description="Write the name of the reviewer")
    

structured_model = model.with_structured_output(Review)

result = structured_model.invoke("""I have been using the OnePlus 13R for two weeks, and overall it feels like a very well-balanced daily driver. Performance is smooth for social media, streaming, and light gaming, and the display gets bright enough outdoors. Charging speeds are still a highlight, topping up the battery quickly in the morning.

However, camera consistency in low light is average, and the ultra-wide lens feels noticeably softer than the main sensor. Software updates are decent, though a few pre-installed apps still pop up after setup.

Pros:
Fast charging and reliable daily performance
Bright, smooth display
Good value for money

Cons:
Average low-light camera quality
Some pre-installed bloatware

Review by Aastha Rai
""")

print(result)