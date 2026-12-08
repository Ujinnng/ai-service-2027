import sqlite3

# DB 통로를 열어주는 함수
def get_db_conn():
    # FastAPI 특성상 여러 요청이 동시에 들어올 수 있으므로 check_same_thread=False가 필요합니다.
    conn = sqlite3.connect("todo_list.db", check_same_thread=False)
    return conn

# 최초 실행 시 테이블을 생성하는 함수
def init_db():
    conn = get_db_conn()
    cur = conn.cursor()
    cur.execute('''
        CREATE TABLE IF NOT EXISTS todo_list (
            task_id INTEGER PRIMARY KEY AUTOINCREMENT,
            task TEXT NOT NULL,
            completed INTEGER DEFAULT 0,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close() # 작업 후에는 닫아줍니다.
