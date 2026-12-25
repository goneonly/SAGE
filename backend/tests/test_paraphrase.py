# 쉬운 설명 API 테스트 — 캐시 재사용, 레벨별 설명, 준비 중, 하루 한도(429), 로그인·입력 검사

from datetime import timedelta

import pytest
from sqlalchemy import func, select

from app.api.routes import paraphrase as paraphrase_route
from app.core.config import settings
from app.models.paraphrase_usage import ParaphraseUsage
from app.models.term_cache import TermCache
from app.models.user import User, UserLevel
from tests.conftest import TestingSessionLocal

URL = "/api/paraphrase"


@pytest.fixture
def db(client):
    session = TestingSessionLocal()
    yield session
    session.close()


def used_count(db) -> int:
    db.expire_all()
    return db.scalar(select(func.coalesce(func.sum(ParaphraseUsage.count), 0)))


def cache_rows(db) -> int:
    return db.scalar(select(func.count()).select_from(TermCache))


def test_login_required(client):
    assert client.post(URL, json={"text": "PER"}).status_code == 401


def test_first_call_saves_and_second_uses_cache(client, auth_headers, db):
    first = client.post(URL, json={"text": "PER"}, headers=auth_headers)
    assert first.status_code == 200
    assert first.json()["ready"] is True
    assert first.json()["cached"] is False
    assert first.json()["term_ko"] == "주가수익비율"
    assert first.json()["term_en"] == "P/E ratio"

    second = client.post(URL, json={"text": " per "}, headers=auth_headers)
    assert second.json()["cached"] is True
    assert second.json()["explanation"] == first.json()["explanation"]

    # 새로 만든 첫 번째만 센다
    assert used_count(db) == 1
    assert db.scalar(select(TermCache.model)) == "sample"


def test_explanation_follows_user_level(client, auth_headers, db):
    beginner = client.post(URL, json={"text": "PER"}, headers=auth_headers).json()
    user = db.scalar(select(User))
    user.level = UserLevel.advanced
    db.commit()

    advanced = client.post(URL, json={"text": "PER"}, headers=auth_headers).json()
    assert advanced["cached"] is False
    assert advanced["explanation"] != beginner["explanation"]


def test_unknown_text_is_not_saved_or_counted(client, auth_headers, db):
    res = client.post(URL, json={"text": "아직 없는 용어"}, headers=auth_headers)
    assert res.status_code == 200
    assert res.json()["ready"] is False
    assert res.json()["explanation"] is None
    assert cache_rows(db) == 0
    assert used_count(db) == 0


def test_daily_limit_blocks_new_but_not_cached(client, auth_headers, db, monkeypatch):
    monkeypatch.setattr(settings, "paraphrase_daily_limit", 2)
    for text in ["PER", "EPS"]:
        assert client.post(URL, json={"text": text}, headers=auth_headers).status_code == 200

    assert client.post(URL, json={"text": "CPI"}, headers=auth_headers).status_code == 429
    cached = client.post(URL, json={"text": "PER"}, headers=auth_headers)
    assert cached.status_code == 200
    assert cached.json()["cached"] is True
    assert used_count(db) == 2


def test_limit_resets_next_day(client, auth_headers, db, monkeypatch):
    monkeypatch.setattr(settings, "paraphrase_daily_limit", 1)
    client.post(URL, json={"text": "PER"}, headers=auth_headers)
    assert client.post(URL, json={"text": "EPS"}, headers=auth_headers).status_code == 429

    # 기록을 어제 것으로 바꾸면 오늘은 새로 시작한다
    usage = db.scalar(select(ParaphraseUsage))
    usage.used_on = usage.used_on - timedelta(days=1)
    db.commit()
    assert client.post(URL, json={"text": "EPS"}, headers=auth_headers).status_code == 200


def test_cache_hit_does_not_call_generator(client, auth_headers, monkeypatch):
    client.post(URL, json={"text": "PER"}, headers=auth_headers)

    def should_not_run(text, level):
        raise AssertionError("캐시에 있는데 생성기를 불렀다")

    monkeypatch.setattr(paraphrase_route, "generate", should_not_run)
    assert client.post(URL, json={"text": "PER"}, headers=auth_headers).status_code == 200


def test_unknown_article_returns_404(client, auth_headers):
    res = client.post(URL, json={"text": "PER", "article_id": 999}, headers=auth_headers)
    assert res.status_code == 404


@pytest.mark.parametrize("text", ["", "가" * 501])
def test_invalid_text_length(client, auth_headers, text):
    assert client.post(URL, json={"text": text}, headers=auth_headers).status_code == 422
