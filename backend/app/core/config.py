# 설정값 — .env 에서 DB 주소·JWT 비밀키·API 키를 읽어 settings 로 제공

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env")

    database_url: str
    jwt_secret_key: str
    # Claude API 키는 Day 16(Claude 연결)부터 쓴다 — 기본값 "" 이라 .env 에 아직 없어도 서버가 켜진다.
    # 위 두 값은 기본값이 없어서 .env 에 없으면 시작할 때 바로 에러(빠뜨린 걸 일찍 알게 하려고)
    anthropic_api_key: str = ""
    # 사용자 한 명이 하루에 새 설명을 만들 수 있는 횟수(캐시에서 꺼낸 설명은 세지 않는다)
    paraphrase_daily_limit: int = 30


settings = Settings()
