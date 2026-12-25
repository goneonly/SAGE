# 사용 기록 서비스 — 사용자가 오늘 설명을 몇 번 만들었는지 찾고, 한 번 쓸 때마다 1 올린다

from datetime import date, datetime
from zoneinfo import ZoneInfo

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.paraphrase_usage import ParaphraseUsage

KST = ZoneInfo("Asia/Seoul")


def today_kst() -> date:
    # 서버 시계가 UTC 여도 한국 날짜로 센다 - 한국 시간 자정에 초기화
    return datetime.now(KST).date()


def get_usage(db: Session, user_id: int) -> ParaphraseUsage | None:
    return db.scalar(
        select(ParaphraseUsage).where(
            ParaphraseUsage.user_id == user_id,
            ParaphraseUsage.used_on == today_kst(),
        )
    )


def add_usage(db: Session, user_id: int) -> None:
    usage = get_usage(db, user_id)
    # 오늘 처음이면 0 으로 새 줄을 만든다
    if usage is None:
        usage = ParaphraseUsage(user_id=user_id, used_on=today_kst(), count=0)
        db.add(usage)
    usage.count += 1
    db.commit()
