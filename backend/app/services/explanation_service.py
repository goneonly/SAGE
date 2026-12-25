# 설명 생성기 — 용어와 레벨을 받아 설명을 만든다(지금은 미리 써 둔 설명, Day 16 에 Claude 로 교체)

import json
from dataclasses import dataclass
from pathlib import Path

from app.models.user import UserLevel
from app.services.cache_service import normalize_text

SAMPLE_PATH = Path(__file__).with_name("sample_terms.json")


@dataclass
class Explanation:
    explanation: str
    term_ko: str
    term_en: str
    model: str


def load_terms() -> dict[str, dict]:
    # 이름마다 같은 설명을 연결한다 — "PER" 로도 "P/E ratio" 로도 찾을 수 있게
    terms = json.loads(SAMPLE_PATH.read_text(encoding="utf-8"))
    result = {}
    for term in terms:
        for name in term["names"]:
            result[normalize_text(name)] = term
    return result


SAMPLE_TERMS = load_terms()


def generate(text: str, level: UserLevel) -> Explanation | None:
    term = SAMPLE_TERMS.get(normalize_text(text))
    if term is None:
        return None
    return Explanation(
        explanation=term["levels"][level.value],
        term_ko=term["term_ko"],
        term_en=term["term_en"],
        model="sample",
    )
