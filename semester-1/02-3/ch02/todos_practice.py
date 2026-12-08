from fastapi import FastAPI, Header

app = FastAPI()

todos = [
    {"id": 1, "title": "study_fastapi", "done": False},
    {"id": 2, "title": "do_homework", "done": True},
    {"id": 3, "title": "clean_room", "done": False},
]
