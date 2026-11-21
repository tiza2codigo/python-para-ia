from typing import Literal

import ollama
import pandas as pd
from pydantic import BaseModel, Field

class ReviewInfo(BaseModel):
    sentiment: Literal["positive", "negative", "neutral"]
    keywords: list[str] = Field(min_length=3, max_length=3)

schema = ReviewInfo.model_json_schema()

reviews = pd.read_csv("data/review_texts.csv")
OPTIONS = {"temperature": 0, "seed": 42, "num_predict": 300}
for text in reviews.text[24:27]:
    messages = [{"role": "user", "content": "Analyze this review: " + text}]
    response = ollama.chat(model="qwen3:1.7b", messages=messages, think=False,
                           options=OPTIONS, format=schema)
    info = ReviewInfo.model_validate_json(response.message.content)
    print(info.sentiment, info.keywords)
