from pydantic import BaseModel, Field
from enum import Enum
from typing import Optional

class SeasonEnum(str, Enum):
    spring = "spring"
    summer = "summer"
    autumn = "autumn"
    winter = "winter"
    all_year = "all_year"

class Flower(BaseModel):
    id: int = Field(..., description="Уникальный ID цветка")
    name: str = Field(..., min_length=1, max_length=100, description="Название цветка")
    type: str = Field(..., min_length=1, max_length=50, description="Тип цветка (роза, тюльпан и т.д.)")
    price: float = Field(..., gt=0, description="Цена в рублях")
    season: SeasonEnum = Field(..., description="Сезонность цветения")

    class Config:
        use_enum_values = True

class FlowerCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    type: str = Field(..., min_length=1, max_length=50)
    price: float = Field(..., gt=0)
    season: SeasonEnum