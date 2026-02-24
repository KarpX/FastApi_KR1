import re

from pydantic import BaseModel, Field, field_validator


class User(BaseModel):
    name: str
    age: int

class Feedback(BaseModel):
    name: str = Field(min_length=2, max_length=50)
    message: str = Field(min_length=10, max_length=500)

    @field_validator("message")
    def message_received(cls, value):
        bad_words = ["плохо", "ужасно", "кринж", "рофл", "вайб"]
        pattern = re.compile(rf"\b({"|".join(bad_words)})\w*\b", re.IGNORECASE)

        if pattern.search(value):
            raise ValueError("Использование недопустимых слов")
        return value