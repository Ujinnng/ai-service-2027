"""2학기 - 05-1 실습하기: 이미지와 PDF로 재무제표를 분석하는 AI 만들기 (시작 코드)

폴더 구조
    ch01/
    ├── .env
    ├── financial_analysis_starter.py
    ├── images/hw01.png
    └── documents/financial_report.pdf

TODO 를 채워 완성하세요. 제출은 노트북(.ipynb)으로 해도 됩니다.
"""
import base64
import mimetypes
import os
from pathlib import Path

from dotenv import load_dotenv
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_openai import ChatOpenAI

load_dotenv()

# .env의 LLM_MODEL에 적어 둔 모델 ID 읽기
MODEL_NAME = os.environ["LLM_MODEL"]

# 일부 최신 추론(reasoning) 모델은 temperature를 받지 않아요. 그 오류가 나면 temperature=0 을 지우세요.
llm = ChatOpenAI(
    model=MODEL_NAME,
    temperature=0
)


def file_to_base64(file_path: str):

    #파일 읽기
    path = Path(file_path)

    #이미지 종류 확인 : sample.png → image/png, photo.jpg → image/jpeg로 변경
    mime_type = (
        mimetypes.guess_type(path.name)[0]
        or "image/png"
    )

    #Base64 인코딩 -> 문자열 데이터로 변환
    encoded = base64.b64encode(
        path.read_bytes()
    ).decode("utf-8")

    return mime_type, encoded


# ── 01. 먼저 AI에게 전달할 지시를 설계하세요 ──────────────────────────
financial_guidelines = """
# 분석 전반에서 지켜야 할 역할과 규칙
"""

financial_request = """
# 이번 재무자료에서 수행해야 할 구체적인 작업
"""


# ── 02. 재무제표 이미지를 분석하세요 ──────────────────────────────────
IMAGE_PATH = Path("images/hw01.png")

# TODO 1: 파일 존재 여부를 확인하세요.

# TODO 2: 이미지를 Base64 데이터 URL로 변환하세요.
financial_image_url = None

# TODO 3: 공통 지침, 분석 요청, 이미지를 사용하여
# 적절한 메시지를 구성하세요.
image_messages = None

# TODO 4: llm.stream()으로 결과를 출력하세요.
# 비교를 위해 출력한 응답을 image_answer에도 모아두세요.
image_answer = ""


# ── 03. PDF를 Markdown으로 변환하여 분석하세요 ────────────────────────
PDF_PATH = Path("documents/financial_report.pdf")

# TODO 1: PDF 1쪽(hw01.png와 같은 요약 페이지)을 Markdown으로 변환하세요.
# 변환 결과에 PDF 페이지 정보를 포함하세요.
financial_markdown = ""

# TODO 2: 변환 결과를 출력하고 원본 PDF와 비교하세요.

# TODO 3: 이미지 분석에서 사용한 공통 지침과 분석 요청을
# 유지하면서, Markdown 문서를 포함한 메시지를 구성하세요.
pdf_messages = None

# TODO 4: llm.stream()으로 결과를 출력하세요.
# 비교를 위해 출력한 응답을 pdf_answer에도 모아두세요.
pdf_answer = ""
