from fastapi import FastAPI
from app.routers.todos import router

app = FastAPI(title="Todo API")

app.include_router(router)
