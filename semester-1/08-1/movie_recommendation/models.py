from pydantic import BaseModel

class Movie(BaseModel):
    title: str
    description: str
    genre: str

class MovieResponse(BaseModel):
    movie_id: int
    title: str
    description: str
    genre: str

class RecommendationRequest(BaseModel):
    description: str
    top_k: int = 3

class RecommendationResponse(BaseModel):
    movie_id: int
    title: str
    genre: str
    similarity: float
