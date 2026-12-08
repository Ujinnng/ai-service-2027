from collections import Counter

training_data = {
    "수학 공부": "공부", "영어 공부": "공부", "과제 풀기": "공부",
    "헬스장 가기": "운동", "조깅하기": "운동", "배드민턴": "운동",
    "메일 답장": "업무", "회의 준비": "업무", "보고서 작성": "업무",
    "옷 사기": "쇼핑", "마트 가기": "쇼핑", "친구 만나기": "개인"
}

# 거리: 겹치는 글자가 많을수록 가깝다고 보는 간단한 방식
def calculate_distance(text1, text2):
    intersection = len(set(text1) & set(text2))
    return 1 / (intersection + 1e-5)

def simple_knn_vote(neighbors, k=3):
    categories = [category for category, _ in neighbors[:k]]
    votes = Counter(categories)
    return votes.most_common(1)[0][0], dict(votes)

def weighted_knn_vote(neighbors, k=3):
    scores = {}
    for category, distance in neighbors[:k]:
        scores[category] = scores.get(category, 0) + 1 / (distance + 1e-5)
    return max(scores, key=scores.get), scores

def classify_text(new_text, k=3, mode="simple"):
    neighbor_list = [(category, calculate_distance(new_text, text))
                     for text, category in training_data.items()]
    neighbor_list.sort(key=lambda x: x[1])
    if mode == "weighted":
        return weighted_knn_vote(neighbor_list, k)
    return simple_knn_vote(neighbor_list, k)

query = "나 오늘 마트 가서 수학 공부 할 거야"
print(classify_text(query, mode="simple"))
print(classify_text(query, mode="weighted"))
