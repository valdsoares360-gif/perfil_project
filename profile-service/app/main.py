from fastapi import FastAPI
from app.api.routes import router
from app.core.database import engine, Base
from fastapi.staticfiles import StaticFiles

app = FastAPI()


@app.on_event("startup")
async def startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")

app.include_router(router)