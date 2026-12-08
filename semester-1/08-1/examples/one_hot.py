import numpy as np

words = ["dog", "cat", "apple", "banana"]
word_to_index = {w: i for i, w in enumerate(words)}

def one_hot(word):
    vec = np.zeros(len(words))
    if word in word_to_index:
        vec[word_to_index[word]] = 1.0
    return vec

for w in words:
    print(f"{w} → {one_hot(w)}")

# dog → [1. 0. 0. 0.]
# cat → [0. 1. 0. 0.]
# apple → [0. 0. 1. 0.]
# banana → [0. 0. 0. 1.]
