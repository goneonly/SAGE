# 캐시 서비스 테스트 — 이름표(정규화·레벨·기사 구분)와 저장·꺼내기·중복 저장

from datetime import datetime

import pytest

from app.models.article import Article
from app.models.term_cache import TermCache
from app.models.user import UserLevel
from app.services.cache_service import get_cached, make_cache_key, normalize_text, save_cache
from tests.conftest import TestingSessionLocal

BEGINNER = UserLevel.beginner
ADVANCED = UserLevel.advanced


@pytest.fixture
def db(client):
    """빈 테스트 DB 세션 — 테이블 생성·삭제는 client 가 맡는다"""
    with TestingSessionLocal() as session:
        yield session


def save(db, text="P/E Ratio", level=BEGINNER, article_id=None, explanation="쉬운 설명"):
    return save_cache(
        db,
        text=text,
        level=level,
        article_id=article_id,
        explanation=explanation,
        term_ko="주가수익비율",
        term_en="P/E Ratio",
        model="test-model",
    )


def test_normalize_text():
    assert normalize_text("  P/E   Ratio\n") == "p/e ratio"


def test_key_ignores_case_and_spaces():
    key = make_cache_key("P/E Ratio", BEGINNER)
    assert key == make_cache_key("  p/e   ratio ", BEGINNER)
    assert len(key) == 64  # cache_key 칸 길이와 같아야 한다


def test_key_differs_by_level_and_article():
    keys = {
        make_cache_key("It beat.", BEGINNER),
        make_cache_key("It beat.", ADVANCED),
        make_cache_key("It beat.", BEGINNER, 1),
        make_cache_key("It beat.", BEGINNER, 2),
    }
    assert len(keys) == 4


def test_miss_returns_none(db):
    assert get_cached(db, "P/E Ratio", BEGINNER) is None


def test_hit_only_for_same_level(db):
    saved = save(db)
    assert get_cached(db, "p/e  ratio", BEGINNER).id == saved.id
    assert get_cached(db, "P/E Ratio", ADVANCED) is None


def test_saving_twice_returns_first(db):
    first = save(db, explanation="먼저 저장된 설명")
    second = save(db, text="p/e ratio", explanation="나중 설명")
    assert second.id == first.id
    assert second.explanation == "먼저 저장된 설명"
    assert db.query(TermCache).count() == 1


def test_deleting_article_deletes_its_sentences_only(db):
    article = Article(
        source="Test",
        title="t",
        body="b",
        url="https://example.com/cache",
        published_at=datetime(2026, 12, 1),
        tickers=["AAPL"],
    )
    db.add(article)
    db.commit()
    save(db)
    save(db, text="It beat.", article_id=article.id)

    db.delete(article)
    db.commit()

    assert [row.original_text for row in db.query(TermCache)] == ["P/E Ratio"]
