from pydantic import BaseModel  # Pydantic 모델의 기본 클래스 import

# Creature라는 데이터 모델 정의
# BaseModel을 상속하면 타입 검증과 데이터 변환 기능이 자동으로 제공됨
class Creature(BaseModel):
    name: str         # 생물의 이름 (문자열, 필수)
    country: str      # 발견된 국가 (문자열, 필수)
    area: str         # 서식 지역 (문자열, 필수)
    description: str  # 생물에 대한 설명 (문자열, 필수)
    aka: str          # 다른 이름(별칭) (문자열, 필수)

# Creature 모델을 기반으로 객체 생성
# 객체 생성 시 Pydantic이 필드 존재 여부와 타입을 자동으로 검사함
thing = Creature(
    name="yeti",
    country="CN",
    area="Himalayas",
    description="Hirsute Himalayan",
    aka="Abominable Snowman"
)

# Pydantic 객체는 딕셔너리가 아니라 객체이므로
# 점(.) 표기법으로 속성에 접근할 수 있음
print("Name is", thing.name)
