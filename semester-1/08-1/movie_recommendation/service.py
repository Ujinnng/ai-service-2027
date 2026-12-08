from typing import List, Dict
from database import load_movies, get_embeddings_for_all_movies, add_movie
from embedding import embedder

def find_all_movies() -> List[Dict]:
    return load_movies()

def recommend_movies(description: str, top_k: int = 3) -> List[Dict]:
    input_vector = embedder.embed_text(description)          # 1. 입력 → 벡터
    embeddings = get_embeddings_for_all_movies()             # 2. 모든 영화 → 벡터

    recommendations = []
    for movie in load_movies():                              # 3. 코사인 유사도 계산
        similarity = embedder.cosine_similarity(input_vector, embeddings[movie['movie_id']])
        recommendations.append({
            'movie_id': movie['movie_id'],
            'title': movie['title'],
            'genre': movie['genre'],
            'similarity': round(similarity, 4)
        })

    recommendations.sort(key=lambda x: x['similarity'], reverse=True)   # 4. 정렬
    return recommendations[:top_k]

def insert_movie(title: str, description: str, genre: str) -> Dict:
    return add_movie(title, description, genre)
