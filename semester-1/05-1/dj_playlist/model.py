from pydantic import BaseModel
class SongRequest(BaseModel):
	# TODO 1: 신청곡의 속성들을 타입 힌트와 함께 정의하세요.
	id: int
	title: str
	artist: # (힌트: 문자열)
	requester: # (힌트: 문자열)
	is_played: # (힌트: 불리언, 기본값은 False)
