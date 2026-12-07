from typing import Literal

from pydantic import BaseModel, Field, field_validator

TargetAudience = Literal["boss", "colleague", "client", "team"]


class ConvertRequest(BaseModel):
    """말투 변환 요청 스키마."""

    text: str = Field(..., min_length=1, description="변환할 원문")
    target_audience: TargetAudience = Field(
        ...,
        description="수신 대상 (boss / colleague / client / team)",
    )

    @field_validator("text")
    @classmethod
    def validate_text_not_blank(cls, value: str) -> str:
        """공백만 입력된 원문을 거부한다."""
        if not value.strip():
            raise ValueError("text 필드는 필수입니다.")
        return value


class ConvertResponse(BaseModel):
    """말투 변환 응답 스키마."""

    converted_text: str = Field(..., description="변환된 업무 메시지")
    target_audience: TargetAudience = Field(..., description="적용된 수신 대상")
    original_text: str = Field(..., description="원문 텍스트")


class HealthResponse(BaseModel):
    """서버 상태 확인 응답 스키마."""

    status: str = Field(default="ok", description="서버 상태")
