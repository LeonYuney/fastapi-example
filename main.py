import logging
import uvicorn
from fastapi import FastAPI
from src.controllers.flowers import router as flowers_router

logger = logging.getLogger(__name__)

app = FastAPI(
    title="🌸 Flower Shop API",
    description="API для онлайн-магазина цветов с поиском по сезонности",
    version="1.0.0",
)

app.include_router(flowers_router)

@app.get("/")
async def root():
    return {
        "message": "🌷 Добро пожаловать в Flower Shop API!",
        "docs": "/docs",
        "endpoints": {
            "GET /flowers": "Список всех цветов",
            "GET /flowers/{id}": "Цветок по ID",
            "GET /flowers/search/season?season=summer": "🔍 Поиск по сезону",
            "POST /flowers": "Добавить цветок",
            "DELETE /flowers/{id}": "Удалить цветок"
        }
    }

def main():
    logger.info('🌸 Flower Shop API started')
    uvicorn.run("main:app", host="0.0.0.0", port=8002, reload=True)

if __name__ == "__main__":
    main()