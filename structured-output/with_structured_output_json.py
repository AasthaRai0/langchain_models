from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from typing import TypedDict, Annotated, Optional, Literal
from pydantic import BaseModel, Field

load_dotenv()

model = ChatOpenAI()

# schema
json_schema = {
  "title": "Review",
  "type": "object",
  "properties": {
    "key_themes": {
      "type": "array",
      "items": {
        "type": "string"
      },
      "description": "Write down all the key themes discussed in the review in a list"
    },
    "summary": {
      "type": "string",
      "description": "A brief summary of the review"
    },
    "sentiment": {
      "type": "string",
      "enum": ["pos", "neg"],
      "description": "Return sentiment of the review either negative, positive or neutral"
    },
    "pros": {
      "type": ["array", "null"],
      "items": {
        "type": "string"
      },
      "description": "Write down all the pros inside a list"
    },
    "cons": {
      "type": ["array", "null"],
      "items": {
        "type": "string"
      },
      "description": "Write down all the cons inside a list"
    },
    "name": {
      "type": ["string", "null"],
      "description": "Write the name of the reviewer"
    }
  },
  "required": ["key_themes", "summary", "sentiment"]
}


structured_model = model.with_structured_output(json_schema)

result = structured_model.invoke("""I recently picked up the MacBook Air M3 for college and coding projects, and it has been fantastic so far. The M3 chip handles VS Code, Docker, and dozens of browser tabs without breaking a sweat, and since it's fanless, it stays completely silent. The battery easily gets me through 14-15 hours of classes and late-night study sessions, so I barely carry my charger anymore.

The Retina display looks crisp and vibrant, and the build quality feels super solid yet lightweight enough to slip into any backpack. However, the base 8GB RAM and 256GB SSD feel outdated in 2026, especially when upgrading to 16GB/512GB costs a lot extra. Also, having only two USB-C ports means I constantly need a dongle to connect external accessories.

Pros:
Silent fanless design with strong M3 performance
Amazing all-day battery life (14-15 hours)
Lightweight, durable aluminum build and sharp display

Cons:
Expensive RAM and storage upgrade pricing
Only two USB-C ports (requires a dongle for most peripherals)

Review by Aastha Rai
""")

print(result)