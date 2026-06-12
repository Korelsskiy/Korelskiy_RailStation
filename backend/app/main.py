import os

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .routers.trains import router as trains_router

app = FastAPI(
    title="Kazansky Station Information Base API",
    description="API для карточек прибывающих и отправляющихся поездов Казанского вокзала Москвы",
    version="1.0.0",
)

frontend_origin = os.getenv("FRONTEND_ORIGIN", "http://localhost:4200")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[frontend_origin, "http://127.0.0.1:4200"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(trains_router)


@app.get("/")
def root():
    return {
        "project": "Информационная база Казанского вокзала",
        "docs": "/docs",
        "health": "ok",
    }
