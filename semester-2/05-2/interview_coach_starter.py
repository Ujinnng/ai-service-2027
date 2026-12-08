"""2학기 - 05-2 실습 과제: AI 면접 답변 코치 만들기 (시작 코드)

05-1에서 만든 .env(OPENAI_API_KEY, LLM_MODEL, LANGSMITH_*)를 그대로 사용합니다.
TODO 를 채워 ChatPromptTemplate | model | StrOutputParser 체인을 완성하세요.
"""
import os

from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI

load_dotenv()

# .env의 LLM_MODEL에 적어 둔 모델 ID 읽기
MODEL_NAME = os.environ["LLM_MODEL"]

# 일부 최신 추론(reasoning) 모델은 temperature를 받지 않아요. 그 오류가 나면 temperature=0 을 지우세요.
model = ChatOpenAI(
    model=MODEL_NAME,
    temperature=0
)

output_parser = StrOutputParser()

# TODO: AI의 역할과 서비스 기본 규칙(system)과 사용자 입력(human)을 구분해 설계하세요.
#       job / question / answer 중 어떤 값을 입력 변수로 쓸지 직접 판단하세요.
#       출력에는 아래 네 부분이 포함되어야 합니다.
#         # 답변에서 잘한 점
#         # 보완하면 좋을 점
#         # 면접관이 추가로 궁금해할 점
#         # 개선 방향
coach_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        TODO: AI 면접 코치의 역할과 규칙
        """
    ),
    (
        "human",
        """
        TODO: 지원 직무, 면접 질문, 학생 답변을 넣을 자리
        """
    ),
])

coach_chain = coach_prompt | model | output_parser

input_data = {
    "job": "백엔드 개발자",
    "question": "팀 프로젝트에서 갈등을 해결한 경험을 말해주세요.",
    "answer": """
    프로젝트를 하다가 팀원과 의견이 달랐습니다.
    처음에는 서로 주장만 했는데 회의를 해서 역할을 다시 정했습니다.
    이후 프로젝트를 잘 마무리했습니다.
    """
}

test_cases = [
    {
        "job": "프론트엔드 개발자",
        "question": "본인의 장점과 단점을 설명해주세요.",
        "answer": """
        저는 맡은 일을 끝까지 하는 편입니다.
        하지만 완벽하게 하려다 시간이 오래 걸릴 때가 있습니다.
        """
    },
    {
        "job": "AI 개발자",
        "question": "최근 관심 있게 공부한 기술은 무엇인가요?",
        "answer": """
        최근에는 RAG에 관심이 있어서 개인적으로 공부하고 있습니다.
        """
    },
    {
        "job": "백엔드 개발자",
        "question": "협업 과정에서 어려웠던 점을 설명해주세요.",
        "answer": """
        팀원들과 API 명세가 맞지 않아 문제가 생긴 적이 있습니다.
        """
    }
]

# TODO: 추가 테스트 — ①~⑥ 조건 중 2개 이상을 골라 직접 테스트 데이터를 만들어 추가하세요.
my_test_cases = []


if __name__ == "__main__":
    for data in [input_data, *test_cases, *my_test_cases]:
        print("=" * 60)
        print(f"[{data['job']}] {data['question']}")
        print("-" * 60)
        for chunk in coach_chain.stream(data):
            print(chunk, end="", flush=True)
        print()
