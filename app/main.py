from fastapi import FastAPI
from app.router import router

app = FastAPI(
    title="Customer API"
)

app.include_router(router)