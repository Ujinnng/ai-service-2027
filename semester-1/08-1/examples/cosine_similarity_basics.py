import numpy as np

# 영화 특징 벡터 [액션성, 로맨스성]
movies = {
    '어벤져스': np.array([0.9, 0.1]),
    '범죄도시': np.array([0.8, 0.2]),
    '어바웃타임': np.array([0.1, 0.9]),
    '노트북': np.array([0.2, 0.8])
}

def cos_sim(A, B):
    dot_product = np.dot(A, B)          # 내적
    norm_a = np.linalg.norm(A)          # A의 길이
    norm_b = np.linalg.norm(B)          # B의 길이
    return dot_product / (norm_a * norm_b)

sim1 = cos_sim(movies['어벤져스'], movies['범죄도시'])
print(f"어벤져스 vs 범죄도시: {sim1:.4f}")

sim2 = cos_sim(movies['어벤져스'], movies['어바웃타임'])
print(f"어벤져스 vs 어바웃타임: {sim2:.4f}")

# 2-4. 직접 계산해보기
movie1 = np.array([0.7, 0.3, 0.2])  # 액션, 로맨스, 드라마
movie2 = np.array([0.8, 0.2, 0.1])

dot_product = np.dot(movie1, movie2)  # 0.7*0.8 + 0.3*0.2 + 0.2*0.1 = 0.64
norm1 = np.linalg.norm(movie1)        # √(0.49 + 0.09 + 0.04) ≈ 0.787
norm2 = np.linalg.norm(movie2)        # √(0.64 + 0.04 + 0.01) ≈ 0.831

similarity = dot_product / (norm1 * norm2)  # 0.64 / (0.787 * 0.831) ≈ 0.98
print(f"유사도: {similarity:.4f}")  # 0.9785
