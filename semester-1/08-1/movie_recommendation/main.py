from fastapi import FastAPI
from typing import List
import service
from models import Movie, MovieResponse, RecommendationRequest, RecommendationResponse

app = FastAPI(title="영화 추천 API - 벡터 유사도 기반")

@app.get("/movies", response_model=List[MovieResponse])
def get_movies():
    return service.find_all_movies()

@app.post("/movies")
def create_movie(movie: Movie):
    new_movie = service.insert_movie(movie.title, movie.description, movie.genre)
    return {"message": "영화가 성공적으로 추가되었습니다.", "movie": new_movie}

@app.post("/recommend", response_model=List[RecommendationResponse])
def recommend(request: RecommendationRequest):
    return service.recommend_movies(request.description, request.top_k)
