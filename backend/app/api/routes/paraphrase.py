# 쉬운 설명 API — 캐시 → 하루 한도 → 생성기 → 저장 순서로 설명을 돌려준다, 로그인 필요

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.api.deps import get_current_user
from app.core.config import settings
from app.db.session import get_db
from app.models.article import Article
from app.models.term_cache import TermCache
from app.models.user import User
from app.schemas.paraphrase import ParaphraseRequest, ParaphraseResponse
from app.services.cache_service import get_cached, save_cache
from app.services.explanation_service import generate
from app.services.usage_service import add_usage, get_usage

router = APIRouter(prefix="/api/paraphrase", tags=["paraphrase"])


def to_response(row: TermCache, cached: bool) -> ParaphraseResponse:
    return ParaphraseResponse(
        ready=True,
        cached=cached,
        term_ko=row.term_ko,
        term_en=row.term_en,
        explanation=row.explanation,
    )


@router.post("", response_model=ParaphraseResponse)
def paraphrase(
    body: ParaphraseRequest,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    if body.article_id is not None and db.get(Article, body.article_id) is None:
        raise HTTPException(status_code=404, detail="기사를 찾을 수 없습니다.")

    # 캐시에 있으면 바로 준다 — 하루 한도를 다 써도 볼 수 있다
    cached = get_cached(db, body.text, user.level, body.article_id)
    if cached is not None:
        return to_response(cached, cached=True)

    # 오늘 횟수를 다 썼으면 거절한다
    usage = get_usage(db, user.id)
    if usage is not None and usage.count >= settings.paraphrase_daily_limit:
        raise HTTPException(
            status_code=429, detail="오늘 볼 수 있는 새 설명을 모두 사용했습니다.")

    # 여기부터 새 설명을 만든다(Day 16 부터 요금이 드는 곳)
    result = generate(body.text, user.level)

    # 준비된 설명이 없으면 "준비 중"으로 답한다 — 저장하면 나중에 설명이 생겨도 계속 "준비 중"이 나온다
    if result is None:
        return ParaphraseResponse(ready=False)

    # 다음에 다시 쓰도록 저장한다
    saved = save_cache(
        db,
        text=body.text,
        level=user.level,
        article_id=body.article_id,
        explanation=result.explanation,
        term_ko=result.term_ko,
        term_en=result.term_en,
        model=result.model,
    )

    # 새로 만든 것만 센다
    add_usage(db, user.id)
    return to_response(saved, cached=False)
