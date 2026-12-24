# 캐시 서비스 — 캐시 이름표(cache_key)를 만들고, 저장된 설명을 꺼내거나 새로 저장한다

import hashlib

from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models.term_cache import TermCache
from app.models.user import UserLevel


def normalize_text(text: str) -> str:
    # 대소문자와 공백만 다른 글자를 하나로 통일한다
    return " ".join(text.lower().split())


def make_cache_key(text: str, level: UserLevel, article_id: int | None = None) -> str:
    # 용어는 article_id 를 비워 모든 기사가 함께 쓰고, 문장은 기사마다 따로 저장한다
    # level.value: enum 그대로 넣으면 "UserLevel.beginner" 가 되므로 글자만 꺼낸다
    raw = f"{level.value} | {article_id} | {normalize_text(text)}"
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()


def get_cached(
    db: Session, text: str, level: UserLevel, article_id: int | None = None
) -> TermCache | None:
    # 저장된 설명을 찾는다 — 없으면 None(캐시 미스)
    key = make_cache_key(text, level, article_id)
    return db.scalar(select(TermCache).where(TermCache.cache_key == key))


def save_cache(
    db: Session,
    *,
    text: str,
    level: UserLevel,
    article_id: int | None = None,
    explanation: str,
    term_ko: str,
    term_en: str,
    model: str,
) -> TermCache:
    row = TermCache(
        cache_key=make_cache_key(text, level, article_id),
        original_text=text,
        level=level.value,
        article_id=article_id,
        explanation=explanation,
        term_ko=term_ko,
        term_en=term_en,
        model=model,
    )
    db.add(row)
    try:
        db.commit()
    except IntegrityError:
        # 거의 동시에 같은 설명이 먼저 저장됐다 — 내 것은 취소하고 저장된 것을 돌려준다
        db.rollback()
        cached = get_cached(db, text, level, article_id)
        if cached is None:
            raise
        return cached
    db.refresh(row)
    return row
