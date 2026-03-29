from typing import List, Optional
from src.models.flower import Flower, FlowerCreate, SeasonEnum

# Простое хранилище в памяти (для учебного проекта)
_flowers_db: List[Flower] = [
    Flower(id=1, name="Роза красная", type="роза", price=150.0, season=SeasonEnum.summer),
    Flower(id=2, name="Тюльпан", type="тюльпан", price=80.0, season=SeasonEnum.spring),
    Flower(id=3, name="Хризантема", type="хризантема", price=120.0, season=SeasonEnum.autumn),
    Flower(id=4, name="Подснежник", type="подснежник", price=200.0, season=SeasonEnum.winter),
    Flower(id=5, name="Гвоздика", type="гвоздика", price=90.0, season=SeasonEnum.all_year),
]

_next_id = 6

def get_all_flowers() -> List[Flower]:
    return _flowers_db

def get_flower_by_id(flower_id: int) -> Optional[Flower]:
    return next((f for f in _flowers_db if f.id == flower_id), None)

def search_by_season(season: SeasonEnum) -> List[Flower]:
    return [f for f in _flowers_db if f.season == season or f.season == SeasonEnum.all_year]

def add_flower(flower_data: FlowerCreate) -> Flower:
    global _next_id
    new_flower = Flower(id=_next_id, **flower_data.dict())
    _flowers_db.append(new_flower)
    _next_id += 1
    return new_flower

def delete_flower(flower_id: int) -> bool:
    global _flowers_db
    initial_len = len(_flowers_db)
    _flowers_db = [f for f in _flowers_db if f.id != flower_id]
    return len(_flowers_db) < initial_len