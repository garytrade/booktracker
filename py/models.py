from pydantic import BaseModel
from typing import Optional

class Book(BaseModel):
    title: str
    author: str
    genre: str
    status: str
    rating: int
    description: str