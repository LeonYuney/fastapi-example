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


# **async** — это ключевое слово в Python, которое делает функцию асинхронной (корутиной). Оно позволяет функции приостанавливать своё выполнение с помощью `await`, чтобы другие задачи могли выполняться параллельно. В FastAPI это используется для обработки HTTP-запросов без блокировки, особенно при работе с базами данных или сетью. [foxminded](https://foxminded.ua/ru/asinhronnost-python/)

# **@app.get("/")** — это декоратор FastAPI, который привязывает функцию `root()` к маршруту `GET /`. Когда клиент отправляет GET-запрос на корневой путь (`/`), FastAPI автоматически вызывает эту функцию и возвращает её результат в JSON. [fastapi.tiangolo](https://fastapi.tiangolo.com/ru/tutorial/first-steps/)

# **app.include_router(flowers_router)** — подключает роутер из модуля `flowers`, добавляя все его маршруты (например, `/flowers`) к основному приложению. Это помогает структурировать код: разные роутеры отвечают за разные части API. [codelab](https://codelab.pro/kurs-po-fastapi-routery-i-marshrutizacziya-6/)

# **app = FastAPI(title=..., description=..., version=...)** создаёт экземпляр веб-приложения FastAPI. Параметры `title`, `description` и `version` задают метаданные для автоматической документации (Swagger UI на `/docs`), делая API более понятным. [xtool](https://xtool.ru/python/fastapi.fastapi/)

# **logger = logging.getLogger(__name__)** получает логгер для текущего модуля (`__name__` — это имя файла, здесь "main"). Позволяет записывать сообщения (info, error) в логи для отладки и мониторинга. [stackoverflow.forums](https://stackoverflow.forums.wiki/viewtopic.php?t=141567)
