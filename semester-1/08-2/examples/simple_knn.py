# simple_knn.py
from collections import Counter

training_data = {
    "수학 공부": "공부", "영어 공부": "공부", "과제 풀기": "공부",
    "헬스장 가기": "운동", "조깅하기": "운동", "배드민턴": "운동",
    "메일 답장": "업무", "회의 준비": "업무", "보고서 작성": "업무",
    "옷 사기": "쇼핑", "마트 가기": "쇼핑", "친구 만나기": "개인",
}

def simple_knn_vote(neighbors, k=3):
    top_k_neighbors = neighbors[:k]                                  # 1. 가까운 k개 선택
    categories = [category for category, _ in top_k_neighbors]       # 2. 카테고리만 추출
    vote_counts = Counter(categories)                                # 3. 투표 집계
    winner = vote_counts.most_common(1)[0][0]                        # 4. 최다 득표
    return winner, vote_counts


# 2-2. 실행하고 여러 경우로 테스트하기
neighbors = [("공부", 0.05), ("공부", 0.12), ("업무", 0.25), ("쇼핑", 0.45)]

prediction, vote_results = simple_knn_vote(neighbors, k=3)
print("투표 결과:", dict(vote_results))
print("최종 결과:", prediction)

test_cases = [
    # 1️⃣ 기본 케이스
    {"input": "함수 공부", "neighbors": [("공부", 0.1), ("공부", 0.2), ("업무", 0.3)]},
    # 2️⃣ 운동 관련
    {"input": "헬스장", "neighbors": [("운동", 0.1), ("운동", 0.2), ("개인", 0.3)]},
    # 3️⃣ 쇼핑 관련
    {"input": "온라인 쇼핑", "neighbors": [("쇼핑", 0.05), ("쇼핑", 0.1), ("개인", 0.4)]},
    # 4️⃣ 업무 관련
    {"input": "프로젝트 회의", "neighbors": [("업무", 0.08), ("업무", 0.15), ("공부", 0.3)]},
    # 5️⃣ ❗ 경계 케이스 (동점 발생 가능)
    {"input": "애매한 상황", "neighbors": [("공부", 0.1), ("업무", 0.2), ("공부", 0.3), ("업무", 0.4)]},
    # 6️⃣ ❗ 노이즈 데이터 포함
    {"input": "잘못된 데이터", "neighbors": [("쇼핑", 0.05), ("공부", 0.06), ("공부", 0.07)]},
    # 7️⃣ ❗ 가장 가까운 값이 소수 의견인 경우
    {"input": "가까운 소수", "neighbors": [("업무", 0.01), ("공부", 0.2), ("공부", 0.3)]},
    # 8️⃣ ❗ 다양한 카테고리 섞임
    {"input": "복합 상황", "neighbors": [("공부", 0.1), ("운동", 0.15), ("업무", 0.2), ("쇼핑", 0.25)]},
    # 9️⃣ ❗ 거리 차이가 거의 없는 경우
    {"input": "거리 차이 없음", "neighbors": [("공부", 0.1), ("업무", 0.11), ("공부", 0.12)]},
    # 🔟 ❗ k보다 데이터가 적은 경우
    {"input": "데이터 부족", "neighbors": [("운동", 0.1), ("운동", 0.2)]},
]

for i, test in enumerate(test_cases, 1):
    prediction, votes = simple_knn_vote(test["neighbors"], k=3)
    print(f"\n[{i}] 입력: {test['input']}")
    print(f"이웃: {test['neighbors']}")
    print(f"투표: {dict(votes)}")
    print(f"👉 결과: {prediction}")


# 2-3. k값에 따라 결과 비교하기
neighbors = [("업무", 0.01), ("운동", 0.10), ("운동", 0.12),
             ("공부", 0.15), ("공부", 0.18), ("공부", 0.20)]

for k in [1, 3, 5]:
    prediction, votes = simple_knn_vote(neighbors, k)
    print(f"K={k} 투표: {dict(votes)} 결과: {prediction}")


# 2-4. 가중치 투표 구현하기
def weighted_knn_vote(neighbors, k=3):
    scores = {}
    for category, distance in neighbors[:k]:
        similarity = 1 / (distance + 1e-5)       # 거리가 작을수록 점수가 큼 (0으로 나누기 방지)
        scores[category] = scores.get(category, 0) + similarity
    prediction = max(scores, key=scores.get)
    return prediction, scores


neighbors = [("공부", 0.35), ("공부", 0.40), ("공부", 0.45),
             ("업무", 0.05), ("업무", 0.10)]

pred1, votes = simple_knn_vote(neighbors, 5)
pred2, scores = weighted_knn_vote(neighbors, 5)

print("[단순 투표]", dict(votes), "→", pred1)
print("[가중치 투표]", {k: round(v, 2) for k, v in scores.items()}, "→", pred2)
