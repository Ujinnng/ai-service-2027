import sqlite3

# ==========================================
# 1. 데이터베이스 연결 및 테이블 생성
# ==========================================
# 'example.db' 파일과 연결하는 통로(conn)를 엽니다. (파일이 없으면 새로 생성됨)
conn = sqlite3.connect("example.db")

# SQL 명령을 DB로 배달하고 결과를 받아올 일꾼(Cursor)을 생성합니다.
cur = conn.cursor()

# 회원 정보를 담을 'person' 테이블을 만듭니다. (이미 존재하면 건너뜀)
cur.execute('''
CREATE TABLE IF NOT EXISTS person (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    age INTEGER
)
''')
# 변경 사항(테이블 생성)을 실제 파일에 확정 지어 저장합니다.
conn.commit()


# ==========================================
# 2. 데이터 추가 (INSERT)
# ==========================================
print("▶ 데이터를 추가합니다...")

# [방식 A] 물음표(?)를 이용한 튜플 바인딩 (가장 표준적이고 안전한 방식)
cur.execute("INSERT INTO person (name, age) VALUES (?, ?)", ("choi", 25))

# [방식 B] 이름표(:키워드)를 이용한 딕셔너리 매핑
new_person = {"name": "jung", "age": 30}
cur.execute("INSERT INTO person (name, age) VALUES (:name, :age)", new_person)

# 데이터를 밀어넣었으므로 반드시 commit()을 호출해 영구 저장합니다.
conn.commit()


# ==========================================
# 3. 데이터 조회 (SELECT)
# ==========================================
print("\n▶ 현재 저장된 데이터 목록:")

cur.execute("SELECT * FROM person")

# fetchall(): 검색된 모든 데이터를 리스트 안의 튜플 형태로 전부 꺼내옵니다.
rows = cur.fetchall()
for row in rows:
    print(row) # 출력 예: (1, 'choi', 25)


# ==========================================
# 4. 데이터 수정 (UPDATE)
# ==========================================
print("\n▶ 'jung'의 나이를 31살로 수정합니다...")

# 주의: WHERE 절을 써서 누구를 수정할지 정확히 지목해야 합니다. (안 쓰면 전체가 바뀜)
# 이름표(:age, :name)를 달아 빈칸을 만들어 둡니다.
query = "UPDATE person SET age = :age WHERE name = :name"

# SQL 쿼리의 이름표와 똑같은 키(Key)를 가진 딕셔너리를 준비합니다.
params = {"name": "jung", "age": 31}

# 쿼리와 딕셔너리를 함께 넘겨주면, 파이썬이 알아서 안전하게 빈칸을 채워 실행합니다.
cur.execute(query, params)

# 데이터를 수정했으므로 역시 commit() 도장을 찍어줍니다.
conn.commit()


# ==========================================
# 5. 데이터 삭제 (DELETE)
# ==========================================
print("▶ 'choi'의 데이터를 삭제합니다...")

# 파라미터가 1개인 튜플을 만들 때는 반드시 끝에 쉼표(,)를 찍어야 에러가 나지 않습니다.
cur.execute("DELETE FROM person WHERE name = ?", ("choi",))

# 데이터를 삭제했으므로 최종적으로 변경 사항을 저장합니다.
conn.commit()


# ==========================================
# 6. 최종 확인 및 자원 반납 (CLOSE)
# ==========================================
print("\n▶ 수정/삭제 작업 완료 후 최종 데이터 목록:")
cur.execute("SELECT * FROM person")
for row in cur.fetchall():
    print(row)

# 모든 작업이 끝났으므로 일꾼(Cursor)을 퇴근시키고 통로(Connection)를 닫습니다.
# 자원을 반납해야 파일 손상을 막을 수 있습니다.
cur.close()
conn.close()
