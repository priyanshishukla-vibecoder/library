from pydantic import BaseModel, Field
from typing import Optional

# Base model
class BookBase(BaseModel):
    title: str = Field(..., example='The Silent Patient', min_length=2, max_length=100)
    author: str = Field(..., example='Alex Michaelides', min_length=2, max_length=50)

# Create model (POST)
class BookCreate(BookBase):
    id:int = Field(..., example=1,description="Unique identifier for the book")

# Update model (PUT) → optional fields
class BookUpdate(BaseModel):
    title: Optional[str] = Field(None, min_length=2, max_length=100)
    author: Optional[str] = Field(None, min_length=2, max_length=50)

# Respnse model
class Book(BookBase):
    id:int