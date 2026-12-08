import numpy as np

words = ["dog", "cat", "apple", "banana"]
word_to_idx = {word: idx for idx, word in enumerate(words)}
W_embed = np.random.normal(0, 0.1, size=(len(words), 4))

def get_embedding(word):
    # 0과 1을 만들어 곱하지 않고, 해당 번호의 행을 바로 가져옴
    # PyTorch, TensorFlow 같은 딥러닝 프레임워크가 이렇게 동작해요
    idx = word_to_idx.get(word)
    return W_embed[idx] if idx is not None else None

for w in words:
    print(f"{w} → {get_embedding(w)}")
