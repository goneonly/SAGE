# paraphrase_usage 테이블 모양 정의 — 사용자가 하루에 설명을 몇 번 만들었는지 세는 장부

from datetime import date

from sqlalchemy import ForeignKey, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base


class ParaphraseUsage(Base):
    __tablename__ = "paraphrase_usage"
    # 두 칸을 묶어서 중복 금지 — 한 사용자는 하루에 한 줄만 가진다
    __table_args__ = (UniqueConstraint("user_id", "used_on"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id", ondelete="CASCADE"))
    used_on: Mapped[date]
    count: Mapped[int] = mapped_column(default=0)
