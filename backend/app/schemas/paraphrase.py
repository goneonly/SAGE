# 쉬운 설명 API 의 요청·응답 모양 — 글을 받아 한국어 (영어) 머리말과 설명을 돌려준다

from pydantic import BaseModel, Field


class ParaphraseRequest(BaseModel):
    text: str = Field(min_length=1, max_length=500)
    article_id: int | None = None


class ParaphraseResponse(BaseModel):
    ready: bool  # False 면 아직 준비된 설명이 없다("준비 중")
    cached: bool = False
    term_ko: str | None = None
    term_en: str | None = None
    explanation: str | None = None
