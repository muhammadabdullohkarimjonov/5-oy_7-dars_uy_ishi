from pydantic import BaseModel
from typing import Optional
class CategoryCreate(BaseModel):
    name: str

class CategoryResponse(CategoryCreate):
    id: int

    class Config:
        from_attributes = True

class NewsCreate(BaseModel):
    title: str
    image: Optional[str] = None
    video: Optional[str] = None

class NewsResponse(NewsCreate):
    id: int

    class Config:
        from_attributes = True