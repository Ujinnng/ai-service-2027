"""2학기 - 04-1 실습하기: 간단한 인증 코드 저장소 만들기 (시작 코드)

요구사항
- 사용자의 인증 코드를 Redis에 저장합니다.   auth:user01 → 123456
- 인증 코드는 20초 동안만 유효합니다.

TODO 표시된 부분을 채워 보세요.
"""
import time

import redis

redis_client = redis.Redis(
    host="localhost",
    port=6379,
    decode_responses=True
)


def save_auth_code(user_id: str, code: str) -> None:
    key = f"auth:{user_id}"
    # TODO: key에 code를 저장하고 20초 뒤 자동으로 만료되도록 설정하세요.


def check_auth_code(user_id: str, code: str) -> bool:
    key = f"auth:{user_id}"
    # TODO: 저장된 코드를 조회해 입력한 code와 같은지 확인하세요.
    #       조회 결과가 None이면 어떤 상황인지 생각해 보세요.
    return False


if __name__ == "__main__":
    save_auth_code("user01", "123456")
    print("남은 시간:", redis_client.ttl("auth:user01"))
    print("바로 확인:", check_auth_code("user01", "123456"))

    time.sleep(21)
    print("21초 후 남은 시간:", redis_client.ttl("auth:user01"))
    print("21초 후 확인:", check_auth_code("user01", "123456"))
