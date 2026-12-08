import numpy as np

words = ["dog", "cat", "apple", "banana"]
word_to_index = {word: idx for idx, word in enumerate(words)}

def one_hot(word):
    vec = np.zeros(len(words))
    if word in word_to_index:
        vec[word_to_index[word]] = 1.0
    return vec

# 임베딩 행렬: (단어 수 × 임베딩 차원)
W_embed = np.random.normal(0, 0.1, size=(len(words), 4))

def embed_word(word):
    return np.dot(one_hot(word), W_embed)   # One-Hot × 임베딩 행렬

for w in words:
    print(f"{w} → {embed_word(w)}")
