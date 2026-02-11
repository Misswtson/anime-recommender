from fastapi import FastAPI
from app.core.config import settings

app = FastAPI(
    title="Anime Recommendation API",
    version="1.0.0"
)

@app.get("/")
def root():
    return {"message": "Anime Recommender API Running"}

