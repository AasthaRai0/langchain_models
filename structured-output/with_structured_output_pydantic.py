from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from typing import TypedDict, Annotated, Optional, Literal
from pydantic import BaseModel, Field

load_dotenv()

model = ChatOpenAI()

# schema
class Review(BaseModel):

    key_themes: list[str] = Field(description="Write down all the key themes discussed in the review in a list")
    summary: str = Field(description="A brief summary of the review")
    sentiment: Literal["pos", "neg"] = Field(description="Return sentiment of the review either negative, positive or neutral")
    pros: Optional[list[str]] = Field(default=None, description="Write down all the pros inside a list")
    cons: Optional[list[str]] = Field(default=None, description="Write down all the cons inside a list")
    name: Optional[str] = Field(default=None, description="Write the name of the reviewer")
    

structured_model = model.with_structured_output(Review)

result = structured_model.invoke("""I switched to the Logitech MX Master 3S about three weeks ago for coding and daily productivity, and it has completely changed my workflow. The ergonomic shape fits my hand naturally, and I barely feel any wrist fatigue even after 8-hour workdays. The MagSpeed scroll wheel is super satisfying—it lets me fly through thousands of lines of code effortlessly.

The quiet clicks are also a huge upgrade over the previous model, especially when working in a library or shared office. However, being a left-handed user might be a dealbreaker since it's strictly designed for right-handed ergonomics. Also, the Logi Options+ software can occasionally feel buggy and takes up unnecessary background memory. At around $100, it’s definitely on the pricier side for a mouse.

Pros:
Extremely comfortable ergonomic design for long sessions
Fast and precise MagSpeed electromagnetic scroll wheel
Nearly silent clicks and great battery life
Seamless multi-device switching across up to 3 computers

Cons:
Right-handed design only (not suitable for left-handed users)
Software can be slightly buggy at times
Expensive compared to standard wireless mice

Review by Aastha Rai
""")

print(result)