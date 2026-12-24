# term_cache 테이블 모양 정의 — 한 번 만든 설명을 저장해 두는 캐시(이름표·원문·레벨·한국어 뜻)

from datetime import datetime

from sqlalchemy import ForeignKey, String, Text, func
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base


class TermCache(Base):
    __tablename__ = "term_cache"

    id: Mapped[int] = mapped_column(primary_key=True)
    cache_key: Mapped[str] = mapped_column(String(64), unique=True)
    original_text: Mapped[str] = mapped_column(Text)
    level: Mapped[str] = mapped_column(String(20))
    article_id: Mapped[int | None] = mapped_column(
        ForeignKey("articles.id", ondelete="CASCADE"))
    explanation: Mapped[str] = mapped_column(Text)
    term_ko: Mapped[str] = mapped_column(Text)
    term_en: Mapped[str] = mapped_column(Text)
    model: Mapped[str] = mapped_column(String(50))
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())
