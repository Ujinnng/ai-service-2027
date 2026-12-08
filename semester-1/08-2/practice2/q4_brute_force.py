import numpy as np
import time

db_vectors = np.random.rand(100000, 768)
query_vector = np.random.rand(768)

start_time = time.time()

# TODO. 모든 벡터와 query_vector 사이의 거리를 계산하시오.
distances =

# TODO. 가장 가까운 벡터의 인덱스를 찾으시오.
nearest_index =

print(f"가장 가까운 데이터 인덱스: {nearest_index}")
print(f"10만 개 완전 탐색 소요 시간: {time.time() - start_time:.4f} 초")
