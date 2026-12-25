# SAGE

**Smart AI Guidance for Economics**

미국 주식 뉴스를 한국어로 읽고, 모르는 말은 눌러서 바로 이해하는 뉴스 학습 플랫폼

<p>
  <img alt="React" src="https://img.shields.io/badge/React-20232A?style=flat-square&logo=react&logoColor=61DAFB">
  <img alt="TypeScript" src="https://img.shields.io/badge/TypeScript-007ACC?style=flat-square&logo=typescript&logoColor=white">
  <img alt="Vite" src="https://img.shields.io/badge/Vite-646CFF?style=flat-square&logo=vite&logoColor=white">
  <img alt="Tailwind CSS" src="https://img.shields.io/badge/Tailwind_CSS-38B2AC?style=flat-square&logo=tailwind-css&logoColor=white">
  <img alt="FastAPI" src="https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white">
  <img alt="PostgreSQL" src="https://img.shields.io/badge/PostgreSQL-4169E1?style=flat-square&logo=postgresql&logoColor=white">
</p>

> 지금 개발 중입니다. 화면은 예시 데이터로 움직이며, 어디까지 만들었는지는 [진행 상황](#진행-상황)에 있습니다.

## 뉴스 한 편을 읽는 데 검색창을 몇 번이나 여시나요?

주식을 시작하면 뉴스부터 읽으라고 합니다. 하지만 첫 문단에서 모르는 용어를 만나고, 검색하고 돌아오면 어디까지 읽었는지 잊어버립니다. 미국 주식이라면 영어까지 넘어야 합니다.

짧은 요약도 답이 되기는 어렵습니다. 글이 줄어도 어려운 말은 그대로 남기 때문입니다.

SAGE는 막힌 그 자리에서, 읽는 사람의 수준에 맞는 말로 풀어 줍니다. 뉴스를 끝까지 읽는 경험이 쌓이면, 그것이 곧 투자 공부가 됩니다.

## 읽던 자리에서, 내 수준에 맞게

- **검색창을 열지 않아도 됩니다.** 모르는 용어를 누르면 읽던 화면에서 바로 설명합니다.
- **같은 용어도 나에게 맞게 설명합니다.** 기초, 성장, 심화 중 고른 레벨에 따라 깊이가 달라집니다.
- **영어 뉴스를 한국어로 읽습니다.** 원문이 궁금하면 기사마다 영어로 바꿔 볼 수 있습니다. (예정)
- **읽은 만큼 남습니다.** 새로 배운 용어는 단어장에, 다시 볼 기사는 스크랩에 모입니다.

예를 들어 `P/E ratio`를 누르면 레벨에 따라 이렇게 설명합니다.

| 레벨 | 주가수익비율 (P/E ratio) |
| --- | --- |
| 기초 | 회사가 버는 돈에 비해 주가가 비싼지 싼지 보는 숫자예요. |
| 성장 | 주가를 주당순이익(EPS)으로 나눈 값이에요. |
| 심화 | 지난 12개월 이익을 쓰는 후행 P/E와 예상 이익을 쓰는 선행 P/E를 구분해서 봐야 해요. |

## 워크플로우

```mermaid
flowchart TB
    subgraph S1["1. 뉴스 준비 (예정)"]
        direction LR
        A1[미국 주식 뉴스 수집] --> A2[한국어로 번역] --> A3[(뉴스 저장)]
    end

    subgraph S2["2. 읽고 이해하기"]
        direction LR
        B1([용어 클릭]) --> B2{저장된 설명}
        B2 -->|있음| B6([설명 표시])
        B2 -->|없음| B3{오늘 남은 횟수}
        B3 -->|있음| B4[레벨에 맞게 생성] --> B5[(설명 저장)] --> B6
        B3 -->|없음| B7([한도 안내])
    end

    subgraph S3["3. 학습으로 쌓기"]
        direction LR
        C1[단어장과 스크랩에 저장] --> C2[용어 숙련도 기록] --> C3[다음 레벨 제안]
    end

    S1 --> S2 --> S3
```

1. **뉴스 준비**: 미국 주식 뉴스를 모아 기사마다 한 번만 번역하고 저장합니다. (예정)
2. **읽고 이해하기**: 용어를 누르면 저장된 설명을 먼저 찾고, 없을 때만 새로 만듭니다. 한 번 만든 설명은 다시 쓰므로 기다리는 시간과 AI 비용이 줄어듭니다. 하루 횟수는 새로 만든 설명만 셉니다.
3. **학습으로 쌓기**: 배운 용어와 기사를 모으고, 충분히 익히면 다음 레벨을 제안합니다. 레벨을 올릴지는 사용자가 정합니다.

## 기술 스택

| 구분 | 사용 기술 |
| --- | --- |
| 프론트엔드 | React, TypeScript, Vite, Tailwind CSS, Zustand |
| 백엔드 | FastAPI, SQLAlchemy, Alembic, PostgreSQL |
| 테스트와 자동 검사 | pytest, Vitest, GitHub Actions |
| 연결 예정 | Claude API (설명, 번역), Finnhub (미국 주식 뉴스) |

## 진행 상황

| 상태 | 내용 |
| --- | --- |
| 완료 | 주요 화면 (홈, 기사 읽기, 단어장, 스크랩, 설정), 예시 데이터로 동작 |
| 완료 | 회원가입과 로그인, 뉴스, 쉬운 설명 API |
| 예정 | 단어장, 스크랩, 추천 뉴스 API |
| 예정 | 미국 주식 뉴스 수집, 화면과 API 연결, 배포 |
| 예정 | Claude 연결 (지금은 미리 써 둔 용어 12개로 설명) |

자세한 변경 내용은 [CHANGELOG](docs/CHANGELOG.md)에 있습니다.

## 실행 방법

### 화면만 보기

Node.js 20 이상이 필요합니다. 백엔드 없이도 예시 데이터로 볼 수 있습니다.

```bash
cd frontend
npm install
npm run dev
```

### 백엔드 실행하기

Python 3.14와 Docker가 필요합니다.

1. 데이터베이스를 만듭니다. 비밀번호는 원하는 값으로 바꿔 주세요.

   ```bash
   docker run -d --name sage-db -e POSTGRES_USER=sage -e POSTGRES_PASSWORD=비밀번호 -e POSTGRES_DB=sage -p 5433:5432 postgres:16
   ```

2. `backend/.env.example`을 `backend/.env`로 복사하고 값을 채웁니다. `ANTHROPIC_API_KEY`는 아직 비워 두어도 됩니다.

   ```text
   DATABASE_URL=postgresql+psycopg://sage:비밀번호@localhost:5433/sage
   JWT_SECRET_KEY=32자 이상의 임의의 값
   ```

3. 라이브러리를 설치하고 서버를 켭니다.

   ```bash
   cd backend
   python3 -m venv .venv
   .venv/bin/pip install -r requirements.txt
   .venv/bin/alembic upgrade head
   .venv/bin/python -m scripts.seed_articles
   .venv/bin/uvicorn app.main:app --reload
   ```

서버가 켜지면 <http://localhost:8000/docs>에서 API를 직접 눌러 볼 수 있습니다.

### 테스트

```bash
docker exec sage-db createdb -U sage sage_test   # 처음 한 번만
cd backend && .venv/bin/pytest -q
```

```bash
cd frontend && npm test
```

## 폴더 구조

```text
SAGE
├── frontend/                # 화면 (React)
│   └── src/
│       ├── components/      # 여러 화면이 함께 쓰는 부품
│       ├── features/        # 기능별 화면 (홈, 기사 읽기, 단어장, 스크랩 등)
│       ├── lib/             # API 호출, 상태 저장, 공용 함수
│       └── types/           # 타입 정의
├── backend/                 # 서버 (FastAPI)
│   ├── app/
│   │   ├── api/routes/      # API 주소 (로그인, 뉴스, 쉬운 설명)
│   │   ├── core/            # 설정, 비밀번호와 토큰
│   │   ├── db/              # 데이터베이스 연결
│   │   ├── models/          # 테이블 모양
│   │   ├── schemas/         # 요청과 응답 모양
│   │   └── services/        # 설명 만들기, 저장, 횟수 세기
│   ├── alembic/             # 테이블 변경 기록
│   ├── evals/               # 설명 품질 평가
│   ├── scripts/             # 예시 기사 넣기
│   └── tests/               # 테스트
├── docs/                    # 변경 기록
└── .github/workflows/       # 자동 검사
```

## 안내

SAGE는 뉴스를 이해하도록 돕는 학습 서비스이며, 투자를 권유하거나 조언하지 않습니다.
