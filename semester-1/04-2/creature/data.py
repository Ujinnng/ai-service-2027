from model import Creature  # Creature Pydantic 모델 import

# 애플리케이션에서 사용할 가짜 데이터 저장소
# DB 대신 코드 내부 리스트로 Creature 객체들을 관리함
_creatures: list[Creature] = [
    Creature(
        name="yeti",
        country="CN",
        area="Himalayas",
        description="Hirsute Himalayan",
        aka="Abominable Snowman"
    ),
    Creature(
        name="sasquatch",
        country="US",
        area="*",
        description="Yeti's Cousin Eddie",
        aka="Bigfoot"
    )
]

# Creature 객체 목록을 반환하는 함수
# 실제 DB 조회 대신, 현재는 내부 리스트를 그대로 반환함
def get_creatures() -> list[Creature]:
    return _creatures
