import os
from pathlib import Path

from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_upstage import ChatUpstage

from prompts.templates import PROMPTS

# 프로젝트 루트의 .env에서 UPSTAGE_API_KEY 로드 (실행 위치와 무관하게 탐색)
_ENV_PATH = Path(__file__).resolve().parents[2] / ".env"
load_dotenv(dotenv_path=_ENV_PATH)

MODEL_NAME = "solar-pro4"


async def convert_tone(text: str, target_audience: str) -> str:
    """수신 대상에 맞는 시스템 프롬프트로 원문의 말투를 변환한다."""
    if not os.getenv("UPSTAGE_API_KEY"):
        raise RuntimeError("UPSTAGE_API_KEY 환경 변수가 설정되어 있지 않습니다.")

    system_prompt = PROMPTS.get(target_audience)
    if system_prompt is None:
        raise ValueError(f"지원하지 않는 수신 대상입니다: {target_audience}")

    prompt = ChatPromptTemplate.from_messages(
        [
            ("system", system_prompt),
            ("human", "{text}"),
        ]
    )
    chat = ChatUpstage(model=MODEL_NAME)
    chain = prompt | chat

    response = await chain.ainvoke({"text": text})
    content = response.content if isinstance(response.content, str) else str(response.content)
    return content.strip()
