from typing import List
from models import Todo, TodoResponse
from database import get_db_conn

# 데이터베이스에서 가져온 데이터를 파이썬에서 쓰기 좋게 변환하는 역할 수행
def row_to_model(entity: tuple) -> TodoResponse:
    task_id, task, completed, created_at = entity
    return TodoResponse(
        task_id=task_id,
        task=task,
        completed=completed,
        created_at=created_at
    )

def find_all() -> List[TodoResponse]:
    conn = get_db_conn() # 1. DB 연결 통로 열기
    cur = conn.cursor()  # 2. 명령 전달자(커서) 생성

    query = "select * from todo_list"
    cur.execute(query)   # 3. 전체 조회 쿼리 실행

    # 4. 핵심: DB 결과를 Pydantic 모델 리스트로 변환
    results = [row_to_model(row) for row in cur.fetchall()]

    conn.close()         # 5. 통로 닫기 (자원 반납)
    return results       # 6. 변환된 리스트 반환

def insert_one(task: Todo):
    conn = get_db_conn()
    cur = conn.cursor()

    # 1. 값이 들어갈 자리에 이름표(:task)를 붙인 쿼리 준비
    query = "insert into todo_list (task) values (:task)"

    # 2. 쿼리 실행 (모델을 딕셔너리로 변환하여 전달)
    cur.execute(query, task.model_dump())

    conn.commit() # 3. 변경 사항 확정 도장 쾅! (영구 저장)
    conn.close()  # 4. 통로 닫기
