from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from typing import TypedDict, Annotated, Optional, Literal

load_dotenv()

model = ChatOpenAI()

# schema
class Review(TypedDict):

    key_themes: Annotated[list[str], "Write down all the key themes discussed in the review in a list"]
    summary: Annotated[str, "A brief summary of the review"]
    sentiment: Annotated[Literal["pos", "neg"], "Return sentiment of the review either negative, positive or neutral"]
    pros: Annotated[Optional[list[str]], "Write down all the pros inside a list"]
    cons: Annotated[Optional[list[str]], "Write down all the cons inside a list"]
    name: Annotated[Optional[str], "Write the name of the reviewer"]
    

structured_model = model.with_structured_output(Review)

result = structured_model.invoke("""I bought the Sony WH-1000XM5 headphones a month ago for my daily commute and work-from-home calls. The Active Noise Cancellation (ANC) is truly next-level—it completely blocks out metro noise and office chatter. Sound quality is rich and balanced, and the 30-hour battery life means I only charge them once a week.

The microphone clarity during Zoom calls has also improved a lot compared to the previous generation. However, the biggest downside is that they no longer fold flat like the XM4s, making the carrying case much bulkier in my backpack. Also, the earcups can get a little warm after 2-3 hours of continuous use, and the price feels a bit steep if you're on a tight budget.

Pros:
Industry-leading Active Noise Cancellation
Excellent battery life (up to 30 hours)
Clear mic quality for calls and meetings
Lightweight and comfortable fit

Cons:
Non-foldable design makes the case bulky
Earcups trap heat during long sessions
Expensive compared to competitors

Review by Aastha Rai
""")

print(result)