import sqlite3

# ======================================
# 1. DB 연결 및 테이블 생성
# ======================================

conn = sqlite3.connect("lunch.db")
cur = conn.cursor()

# TODO 1: menus 테이블 생성
# 컬럼:
# id (PK)
# menu_name (TEXT)
# rating (INTEGER, 1~5)
# is_spicy (INTEGER, 0 또는 1)

cur.execute("""
-- CREATE TABLE 작성
""")

conn.commit()


# ======================================
# 2. 메뉴 등록 (INSERT)
# ======================================

def add_menu(menu_name, rating, is_spicy):
    # TODO 2:
    # INSERT INTO menus (menu_name, rating, is_spicy) VALUES (?, ?, ?)
    pass


# 테스트 데이터
add_menu("제육볶음", 5, 1)
add_menu("돈까스", 4, 0)
add_menu("김치찌개", 3, 1)

conn.commit()


# ======================================
# 3. 전체 조회 (SELECT)
# ======================================

def get_all_menus():
    # TODO 3:
    # SELECT * FROM menus

    rows = []

    print("\n[전체 메뉴]")
    for row in rows:
        print(row)


get_all_menus()


# ======================================
# 4. 조건 조회 (WHERE)
# ======================================

def get_high_rating_menus():
    # TODO 4:
    # rating >= 4 인 메뉴 조회

    rows = []

    print("\n[인기 메뉴]")
    for row in rows:
        print(row)


get_high_rating_menus()


def get_spicy_menus():
    # TODO 5:
    # is_spicy = 1 인 메뉴 조회

    rows = []

    print("\n[매운 음식]")
    for row in rows:
        print(row)


get_spicy_menus()


# ======================================
# 5. 평점 수정 (UPDATE)
# ======================================

def update_rating(menu_id, new_rating):
    # TODO 6:
    # UPDATE menus SET rating = ? WHERE id = ?

    pass


# 테스트
update_rating(2, 5)

conn.commit()


# ======================================
# 6. 최종 확인
# ======================================

print("\n[수정 후 결과]")
get_all_menus()


# ======================================
# 7. 종료
# ======================================

cur.close()
conn.close()
