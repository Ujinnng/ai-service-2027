from fastapi import FastAPI
from typing import Optional

app = FastAPI()

# 임시 데이터
students = [
    {"id": 1, "name": "김철수", "gender": "남", "major": "컴퓨터"},
    {"id": 2, "name": "이영희", "gender": "여", "major": "디자인"},
    {"id": 3, "name": "박지성", "gender": "남", "major": "컴퓨터"},
]

@app.get("/students")
def get_students(gender: Optional[str] = None, major: Optional[str] = None):
    results = students

    # gender 파라미터가 들어왔을 때만 필터링
    if gender:
        results = [s for s in results if s["gender"] == gender]

    # major 파라미터가 들어왔을 때만 필터링
    if major:
        results = [s for s in results if s["major"] == major]

    return results
