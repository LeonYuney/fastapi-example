from fastapi import APIRouter, HTTPException, Query
from typing import List, Optional
from src.models.flower import Flower, FlowerCreate, SeasonEnum
from src.services import flowers_service

router = APIRouter(prefix="/flowers", tags=["Flowers"])

@router.get("/", response_model=List[Flower], summary="Получить все цветы")
async def get_all():
    return flowers_service.get_all_flowers()

@router.get("/{flower_id}", response_model=Flower, summary="Получить цветок по ID")
async def get_one(flower_id: int):
    flower = flowers_service.get_flower_by_id(flower_id)
    if not flower:
        raise HTTPException(status_code=404, detail="Цветок не найден")
    return flower

@router.get("/search/season", response_model=List[Flower], summary="🔍 Поиск по сезону")
async def search_by_season(season: SeasonEnum = Query(..., description="Сезон: spring, summer, autumn, winter, all_year")):
    return flowers_service.search_by_season(season)

@router.post("/", response_model=Flower, status_code=201, summary="Добавить новый цветок")
async def create_flower(flower: FlowerCreate):
    return flowers_service.add_flower(flower)

@router.delete("/{flower_id}", summary="Удалить цветок")
async def remove_flower(flower_id: int):
    if not flowers_service.delete_flower(flower_id):
        raise HTTPException(status_code=404, detail="Цветок не найден")
    return {"message": f"Цветок #{flower_id} удалён"}