import pandas as pd
import os
from embedding import embedder

CSV_PATH = "data/movies.csv"

def ensure_data_directory():
    os.makedirs("data", exist_ok=True)

def initialize_csv():
    """CSV 파일이 없으면 초기 데이터로 생성"""
    ensure_data_directory()
    if not os.path.exists(CSV_PATH):
        sample_data = {
            'movie_id': [1, 2, 3, 4, 5, 6],
            'title': ['어벤져스', '노트북', '범죄도시', '인셉션', '라라랜드', '매트릭스'],
            'description': [
                '슈퍼히어로들이 세계를 구하는 액션 모험 영화',
                '감동적인 로맨스 드라마',
                '경찰이 범죄 조직을 소탕하는 스릴 액션',
                '판타지 스릴 심리 드라마',
                '로맨스 드라마 음악',
                '액션 판타지 스릴 SF'
            ],
            'genre': ['액션 모험', '로맨스 드라마', '액션 범죄 스릴',
                      '판타지 스릴 심리', '로맨스 드라마', '액션 판타지 스릴']
        }
        pd.DataFrame(sample_data).to_csv(CSV_PATH, index=False, encoding='utf-8-sig')
        print(f"✅ CSV 파일 생성됨: {CSV_PATH}")

def load_movies():
    ensure_data_directory()
    if not os.path.exists(CSV_PATH):
        initialize_csv()
    df = pd.read_csv(CSV_PATH, encoding='utf-8-sig')
    return df.to_dict('records')

def get_all_movies():
    """모든 영화 조회"""
    return load_movies()

def get_movie_by_id(movie_id: int):
    """특정 영화 조회"""
    for movie in load_movies():
        if movie['movie_id'] == movie_id:
            return movie
    return None

def add_movie(title: str, description: str, genre: str):
    movies = load_movies()
    new_id = max([m['movie_id'] for m in movies]) + 1 if movies else 1
    new_movie = {'movie_id': new_id, 'title': title, 'description': description, 'genre': genre}
    movies.append(new_movie)
    pd.DataFrame(movies).to_csv(CSV_PATH, index=False, encoding='utf-8-sig')
    return new_movie

def get_embeddings_for_all_movies():
    """모든 영화 설명을 벡터로 변환 → {movie_id: 벡터}"""
    return {m['movie_id']: embedder.embed_text(m['description']) for m in load_movies()}

initialize_csv()
