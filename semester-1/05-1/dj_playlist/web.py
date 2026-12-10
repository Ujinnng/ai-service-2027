from fastapi import FastAPI, Depends, HTTPException, Query
from model import SongRequest
import data

app = FastAPI()

# --- 의존성 주입 함수 ---
def verify_dj(dj_password: str = Query(...)):
    # TODO 4: dj_password가 "drop_the_beat"가 아니면 401 에러를 발생시키세요.


# --- API 엔드포인트 ---
# 1. 전교생 접근 가능: 현재 대기 중인 플레이리스트 조회 [GET]
# 보안 검사(dependencies)가 없으므로 누구나 볼 수 있습니다.
@app.get("/playlist")
def read_playlist():
    # TODO 5: data.py의 함수를 호출해서 전체 목록을 가져와 반환하세요.



# 2. 방송부 DJ 전용: 새로운 신청곡 리스트에 추가 [POST]
# 반드시 verify_dj 함수(암호 검사)를 통과해야만 실행됩니다.
# TODO 6: POST 메서드와 의존성 주입을 사용하고, 주소는 "/playlist"로 설정하세요.
@app.???(???)
def create_song(song: SongRequest):
    # TODO 7: data.py의 추가 함수를 호출하여 song을 저장하세요.

