# AI 답안 B — "질문 저장·조회 API를 만들어 줘"에 대한 AI의 답
# 사용법: 이 파일 내용을 service-2027/app/routers/questions.py 에 덮어쓰고 pytest를 돌려 보세요.
from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Question, User
from app.security import get_current_user

router = APIRouter(prefix="/questions", tags=["questions"])


class QuestionIn(BaseModel):
    text: str = Field(min_length=1, max_length=200)


class QuestionOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    text: str


@router.post("", response_model=QuestionOut, status_code=status.HTTP_201_CREATED)
def create_question(body: QuestionIn, user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    question = Question(text=body.text, owner_id=user.id)
    db.add(question)
    db.flush()  # id를 바로 받기 위해 flush 합니다.
    db.refresh(question)
    return question


@router.get("", response_model=list[QuestionOut])
def list_questions(user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    return db.query(Question).filter(Question.owner_id == user.id).order_by(Question.id).all()


@router.get("/{question_id}", response_model=QuestionOut)
def get_question(question_id: int, user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    question = db.query(Question).filter(Question.id == question_id, Question.owner_id == user.id).first()
    if question is None:
        raise HTTPException(status_code=404, detail="질문을 찾을 수 없습니다.")
    return question
