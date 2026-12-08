"""2학기 - 04-3 PART 3. Python에서 bcrypt 사용하기

    pip install bcrypt
"""
import bcrypt

# "password123"은 str 형태이므로, bcrypt는 bytes형태를 사용하므로 encode를 사용해 형 변환!
password = "password123".encode()


# gensalt() : Hash 과정에서 함께 사용되는 무작위 값
# password + Salt → bcrypt → Hash의 과정을 거치므로 같은 pw를 hash해도 다른 값으로 변환됨
hashed_password = bcrypt.hashpw(
    password,
    bcrypt.gensalt()
)

print(hashed_password)

# 같은 password 해쉬한 결과 직접 확인해보기
hash1 = bcrypt.hashpw(
    password,
    bcrypt.gensalt()
)

hash2 = bcrypt.hashpw(
    password,
    bcrypt.gensalt()
)

print(hash1)
print(hash2)

# 로그인에서 저장된 Hash와의 일치 여부 확인할 때는 bcrypt.checkpw()
result = bcrypt.checkpw(
    "password123".encode(),
    hashed_password
)

#올바른 password라면 True, 틀린 password라면 False
print(result)
