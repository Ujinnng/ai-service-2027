"""2학기 - 05-3 실습 과제: AI 프로젝트 아이디어 검토 도우미 (시작 코드)

흐름
    프로젝트 제목·설명 입력
      → 설명 글자 수 계산 (원래 제목·설명 유지)          RunnablePassthrough.assign + RunnableLambda
      → 장점 / 개선점 / 예상 질문 분석 (서로 독립)       RunnableParallel
      → 원래 정보 + 분석 결과 모으기
      → 종합 피드백 작성
    여러 프로젝트는 batch() 로 처리합니다.

05-1에서 만든 .env(OPENAI_API_KEY, LLM_MODEL, LANGSMITH_*)를 그대로 사용합니다.
"""
import os
from operator import itemgetter

from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import (
    RunnableLambda,
    RunnableParallel,
    RunnablePassthrough,
)
from langchain_openai import ChatOpenAI

load_dotenv()

# .env의 LLM_MODEL에 적어 둔 모델 ID 읽기
MODEL_NAME = os.environ["LLM_MODEL"]

# 일부 최신 추론(reasoning) 모델은 temperature를 받지 않아요. 그 오류가 나면 temperature=0 을 지우세요.
model = ChatOpenAI(model=MODEL_NAME, temperature=0)
parser = StrOutputParser()

project = {
    "title": "AI 급식 추천 서비스",
    "description": "학생의 음식 선호도를 분석하여 급식 메뉴를 추천한다."
}

# TODO: 서로 다른 프로젝트 3개를 준비하세요.
projects = [
    project,
    # {"title": "...", "description": "..."},
    # {"title": "...", "description": "..."},
]


# 1) 설명 글자 수 계산 — 공백·줄바꿈 포함 len() 기준
def description_length(data: dict) -> int:
    return len(data["description"])


# TODO: 원래 title, description 을 유지하면서 length 키를 추가하세요.
with_length = RunnablePassthrough.assign(
    length=RunnableLambda(description_length)
)

# 2) 세 관점 분석 — TODO: 각 Prompt를 완성하세요.
strength_prompt = ChatPromptTemplate.from_template("""
TODO: 프로젝트의 장점 3가지를 분석하는 Prompt
제목: {title}
설명: {description}
""")

improvement_prompt = ChatPromptTemplate.from_template("""
TODO: 개선이 필요한 부분 3가지를 분석하는 Prompt
제목: {title}
설명: {description}
""")

question_prompt = ChatPromptTemplate.from_template("""
TODO: 발표에서 받을 수 있는 예상 질문 3개를 만드는 Prompt
제목: {title}
설명: {description}
""")

strength_chain = strength_prompt | model | parser
improvement_chain = improvement_prompt | model | parser
question_chain = question_prompt | model | parser

# TODO: 세 분석을 RunnableParallel로 묶으세요.
#       종합 단계에서 필요한 원래 정보(title, description, length)도 함께 전달되도록 하세요.
analysis = RunnableParallel(
    title=itemgetter("title"),
    # description=...,
    # length=...,
    # strengths=...,
    # improvements=...,
    # questions=...,
)

# 3) 종합 피드백 — TODO: Prompt를 완성하세요.
summary_prompt = ChatPromptTemplate.from_template("""
TODO: 원래 프로젝트 정보와 세 분석 결과를 참고하여 종합 의견을 작성하는 Prompt
제목: {title}
""")

# TODO: 최종 결과에 제목, 설명 글자 수, 장점, 개선점, 예상 질문, 종합 의견이 모두 포함되도록 구성하세요.
review_chain = with_length | analysis | RunnablePassthrough.assign(
    summary=summary_prompt | model | parser
)


if __name__ == "__main__":
    results = review_chain.batch(projects, config={"max_concurrency": 3})
    for item, result in zip(projects, results):
        print("=" * 60)
        print(f"[입력] {item['title']}")
        print(result)
