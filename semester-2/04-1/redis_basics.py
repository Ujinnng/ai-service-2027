"""2학기 - 04-1 Redis Python 클라이언트 기본 명령 연습

먼저 Redis 컨테이너를 실행하세요.
    docker run -d --name redis -p 6379:6379 redis
    pip install redis
"""
import redis

# redis 서버 연결하기
redis_client = redis.Redis(
    host="localhost",
    port=6379,
    decode_responses=True
)

# redis 연결 확인하기
result = redis_client.ping()

# 실행결과 -> True
print(result)

# SET name testuser 과 같은 의미
result = redis_client.set("name", "testuser")
print(result)

#GET name 과 같은 명령어
username = redis_client.get("name")
print(username)

# DEL name과 같은 명령어
redis_client.set("name", "testuser")
print(redis_client.get("name"))
redis_client.delete("name")
print(redis_client.get("name"))

#SET code 123456 EX 10 과 같은 의미
redis_client.set(
    "code",
    "123456",
    ex=10
)
print(redis_client.get("code"))

#TTL code 와 같은 의미
print(redis_client.ttl("code"))

# 기존 데이터에 만료 시간 설정하기
redis_client.set(
    "message",
    "hello"
)

# EXPIRE message 30와 같은 명령어
result = redis_client.expire(
    "message",
    30
)
print(result)
print(redis_client.ttl("message"))
