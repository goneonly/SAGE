# CHANGELOG

커밋마다 무엇이 추가·변경·수정됐는지 기록한다. 최신 항목이 위. 작성 규칙은 [CLAUDE.md](../CLAUDE.md) "규칙" 참고.

## chore: README 를 서비스 소개로 새로 쓰기 (2026-12-25)

### 추가
- 서비스 소개, 핵심 기능, 전체 워크플로우 그림, 진행 상황, 실행 방법, 폴더 구조 (`README.md`)

### 변경
- 백엔드 기술 배지 추가, 오래된 화면 사진 3장 제거 (`README.md`)
- 비밀값이 실수로 올라가지 않게 제외 목록 보강: 모든 `.env.*`(예시 파일은 제외), 인증서와 비밀키, DB 백업, `.vercel` (`.gitignore`)

## feat: 용어를 누르면 쉬운 설명을 돌려주는 API 추가 (2026-12-25)

### 추가
- `POST /api/paraphrase` — 캐시에 있으면 바로 주고, 없으면 새로 만들어 저장한 뒤 반환. 로그인 필요, 레벨은 로그인한 사용자 것을 사용. 준비된 설명이 없으면 저장하지 않고 `ready=false` (`backend/app/api/routes/paraphrase.py`, `backend/app/schemas/paraphrase.py`, `backend/app/main.py`)
- 임시 설명 생성기 — 미국 금융 용어 12개의 레벨별 설명을 돌려줌. Claude 는 Day 16 에 연결 (`backend/app/services/explanation_service.py`, `backend/app/services/sample_terms.json`)
- 하루 횟수 제한 — 새로 만든 설명만 세고 한국 시각 자정에 초기화, 넘으면 429. 기본 30번이고 설정으로 변경 가능 (`backend/app/models/paraphrase_usage.py`, `backend/app/services/usage_service.py`, `backend/app/core/config.py`, `backend/alembic/versions/4882da306ddd_create_paraphrase_usage_table.py`, `backend/alembic/env.py`)
- 설명 API 테스트 10개 (`backend/tests/test_paraphrase.py`, `backend/tests/conftest.py`)

### 수정
- Claude 연결 시점이 Day 7 로 남아 있던 주석을 Day 16 으로 정정 (`.github/workflows/backend-ci.yml`, `backend/evals/run_paraphrase_eval.py`)

## feat: 용어 설명 캐시 테이블이랑 저장, 꺼내기 기능 추가 (2026-12-24)

### 추가
- 설명 캐시 테이블 — 이름표(`cache_key`) 중복 금지, 기사가 지워지면 그 기사의 문장 설명도 함께 삭제 (`backend/app/models/term_cache.py`, `backend/alembic/versions/b6515fe3410c_create_term_cache_table.py`, `backend/alembic/env.py`)
- 캐시 서비스 — 대소문자와 공백을 통일해 이름표를 만들고, 레벨과 기사별로 설명을 저장하고 꺼내기. 동시에 저장되면 먼저 저장된 설명을 돌려줌 (`backend/app/services/cache_service.py`)
- 캐시 테스트 7개 (`backend/tests/test_cache_service.py`, `backend/tests/conftest.py`)

## chore: 미국 주식 전용으로 방향 바꾼 내용 문서에 반영 (2026-12-06)

### 변경
- 프로젝트 설명을 미국 주식·한국어 번역 기본·기사별 원문 보기·뜻은 `한국어 (영어)` 형식으로 갱신 (`CLAUDE.md`)

## fix: 뉴스 카드에 마우스 올릴 때 생기던 초록 그림자 없애기 (2026-11-25)

### 수정
- 뉴스 카드 hover 시 아래로 번지던 초록 그라데이션 그림자 제거 — 테두리 색 변화만 남김 (`frontend/src/features/home/ArticleCard.tsx`, `frontend/src/features/scrap/ScrapPage.tsx`)

### 변경
- 더 이상 쓰지 않는 그림자 토큰 `eco-hover-soft` 삭제 (`frontend/tailwind.config.js`)

## feat: 뉴스 API — 기사 테이블·목록/상세·시드 (Day 5, 2026-11-25)

### 추가
- 기사 테이블 모델 — 원문 URL 중복 금지(unique), 발행 시각 색인, 종목 코드 배열 (`backend/app/models/article.py`)
- articles 테이블 마이그레이션 (`backend/alembic/versions/fbfa60b71bee_create_articles_table.py`, `backend/alembic/env.py`)
- 뉴스 응답 스키마 — 목록(본문 제외)·상세(본문 포함)·페이지 묶음(전체 개수) (`backend/app/schemas/news.py`)
- `GET /api/news`(최신순, `limit` 1~100·`offset` 페이지네이션, `q` 제목 검색)·`GET /api/news/{id}`(없으면 404), 로그인 불필요 (`backend/app/api/routes/news.py`, `backend/app/main.py`)
- 샘플 기사 시드 15건 — 프론트 mock 과 같은 기사, url 로 중복 검사해 여러 번 실행해도 안전 (`backend/scripts/seed_articles.py`, `backend/scripts/seed_articles.json`)
- 뉴스 API 테스트 11개 — 정렬·페이지네이션·검색·범위 422·404·시드 중복 방지 (`backend/tests/test_news.py`, `backend/tests/conftest.py`)

### 변경
- 백엔드 파일마다 맨 위에 역할 한 줄 주석, 낡은 Phase 0 설명 정리 (`backend/app/**`, `backend/alembic/env.py`, `backend/tests/conftest.py`)

## chore: 하네스·루프 엔지니어링 — CI 게이트, 평가 루프, 단위 테스트 (2026-11-24)

### 추가
- 백엔드 CI — Postgres 서비스 위에서 `alembic upgrade head`·`alembic check`(모델↔마이그레이션 불일치)·downgrade/upgrade 왕복·pytest·paraphrase 평가 (`.github/workflows/backend-ci.yml`)
- 저장소 규칙 게이트 — PR 마다 CHANGELOG 변경 필수(`skip-changelog` 라벨 예외), gitleaks·프론트 Anthropic 키·`.env` 커밋 차단, `font-serif`/`font-mono` 금지 (`.github/workflows/repo-guards.yml`)
- paraphrase 평가 루프 — 용어×레벨 정답 세트, 규칙 채점(길이·투자 권유 표현·레벨별 어려운 말), 실행기(통과율 기준 미달 시 실패), 채점기 테스트 (`backend/evals/`, `backend/tests/test_eval_rubric.py`)
- 프론트 단위 테스트(vitest) — 추천 뉴스 정렬, 포매터 6개 + `npm test`, 프론트 CI 에 단계 추가 (`frontend/src/features/home/recommend.test.ts`, `frontend/src/lib/format.test.ts`, `frontend/package.json`, `.github/workflows/frontend-ci.yml`)

### 변경
- CLAUDE.md 검증 섹션에 백엔드 테스트·평가 명령과 자동 장치 목록 추가 (`CLAUDE.md`)

### 수정
- users 마이그레이션 downgrade 가 enum 타입 `user_level` 을 남겨 다시 upgrade 할 때 실패하던 문제 — 왕복 검사로 발견 (`backend/alembic/versions/5068fdc7cf5e_create_users_table.py`)

## feat: 소개 페이지를 스크롤·클릭으로 체험하는 인터랙티브 랜딩으로 개편 (2026-11-21)

### 추가
- 6구간 구성(첫 화면 → 기능 소개 → 숫자 → 원문 비교 → 기능 카드 → 마무리), 상단 스크롤 진행 막대 (`features/about/AboutPage.tsx`, `features/about/sections/`)
- 첫 화면 브라우저 창 — 뒤로 누워 있다가 스크롤하면 일어서고 마우스를 따라 기울어짐 (`sections/Hero.tsx`, `about.css`, `BrowserMockup.tsx`)
- 기능 소개 — 화면을 고정해 두고 스크롤로 발견·이해·맞춤·축적 4단계를 넘김. 창 속 하이라이트를 누르면 설명 패널, 레벨 버튼을 누르면 설명이 바뀜. 단계 점으로 이동 (`sections/Showcase.tsx`, `screens.tsx` — 가짜 데이터)
- 숫자 카운트업, 원문 ↔ SAGE 기초 설명을 가운데 선으로 끌어 비교(키보드 좌우 화살표 지원), 기능 카드 6개 (`sections/Numbers.tsx`, `sections/Compare.tsx`, `sections/Features.tsx`)
- 움직임 훅(스크롤 진행도·화면 진입·마우스 기울기)과 등장·카운트업 부품, 움직임 줄이기 설정 존중 (`motion.ts`, `Reveal.tsx`), 문구는 한 파일에 모음 (`content.ts`)

### 삭제
- 기존 정적 섹션 5개와 예전 `Reveal` — 새 구간으로 대체 (`HeroSection`, `HighlightDemoSection`, `LevelPreviewSection`, `LearningStepsSection`, `CtaSection`)

## chore: main 머지 — 사이드바·검색창 정렬 작업을 BE 에 반영 (2026-11-21)

### 변경

- main 의 프론트 변경(사이드바 겹침·메뉴 버튼 위치·검색창 정렬)을 BE 에 합침, CHANGELOG 충돌은 양쪽 항목 모두 유지 (`docs/CHANGELOG.md`)

## feat: day 04 — pytest 자동 테스트, User 프로필·권한 필드 (2026-11-21)

### 추가

- pytest 설정과 인증 API 테스트 10개 — 테스트 전용 DB(`sage_test`)를 `dependency_overrides` 로 끼워 넣고 테스트마다 빈 테이블에서 시작. 가입·중복 409·짧은 비밀번호 422·로그인 401·`/me` 401/200·레벨 변경·없는 레벨 422·`role` 요청 무시 (`backend/pytest.ini`, `backend/tests/conftest.py`, `backend/tests/test_auth.py`)
- User 에 `name`·`phone`·`age`(선택 입력) 와 `role`(user/admin, 기본 user) — 프론트 `User` 타입과 맞춤. `role` 은 가입 요청으로 받지 않음 (`backend/app/models/user.py`, `backend/app/schemas/auth.py`, `backend/app/api/routes/auth.py`)
- 마이그레이션 `4b0b84d10e45` — 컬럼 4개 추가, PostgreSQL enum `user_role` 은 `add_column` 이 만들지 않아 직접 생성·삭제, 기존 유저는 `server_default` 로 `user` (`backend/alembic/versions/4b0b84d10e45_add_profile_fields_and_role_to_users.py`)

## feat: day 04 인증 — 내 정보 조회·레벨 변경 API (2026-11-21)

### 추가

- `GET /api/auth/me` — 토큰의 주인(`get_current_user`) 정보 반환, 비밀번호 해시는 `UserOut` 으로 제외 (`backend/app/api/routes/auth.py`)
- `PATCH /api/auth/me` — 레벨만 변경, 허용 값(beginner·intermediate·advanced) 외에는 422 (`backend/app/api/routes/auth.py`, `backend/app/schemas/auth.py` 의 `LevelUpdate`)

## feat: day 04 인증 — 비밀번호 검증, 토큰 해독, get_current_user (2026-11-21)

### 추가

- `decode_access_token(token) -> int | None` — 알고리즘을 `HS256` 하나로 고정해 해독(`alg=none` 위조 차단), 위조·만료·`sub` 없음·숫자 아님이면 `None` (`backend/app/core/security.py`)
- `get_current_user` 의존성 — `Authorization: Bearer` 헤더의 토큰 → 유저 조회, 해독 실패·DB에 없는 유저(탈퇴)는 모두 같은 401 + `WWW-Authenticate: Bearer` 로 응답 (`backend/app/api/deps.py` 신규)
- 회원가입 비밀번호 검증 — 최소 8자, 72바이트 초과 시 422 "비밀번호가 너무 깁니다."(bcrypt 한도, 한글 1자 = 3바이트) (`backend/app/schemas/auth.py`)
- `pydantic[email]` 의존성 — `EmailStr` 검증에 필요한 email-validator (`backend/requirements.txt`)

### 수정

- `verify_password` 반환 타입을 `bool` 로 바로잡고 `bcrypt.checkpw` 로 비교 (`backend/app/core/security.py`)
- CHANGELOG 의 남아 있던 "미커밋" 제목을 실제 커밋(`0b9b3e2`)으로 정리 (`docs/CHANGELOG.md`)

## feat: 메뉴 버튼을 제목 왼쪽으로, 열어도 위치 고정, 검색창을 신문 왼쪽 끝에 정렬 (2026-11-21)

### 변경

- 메뉴 버튼(`SidebarToggle`)을 제목 아래에서 **제목 왼쪽**으로 — 홈 "추천 뉴스", `PageTitle` 을 쓰는 모든 화면 (`HomePage.tsx`, `PageTitle.tsx`)
- 사이드바를 열어도 메뉴 버튼이 움직이지 않게 — 연 버튼의 위치를 스토어에 넘겨, 열린 사이드바의 닫기 버튼을 정확히 같은 자리에 둔다 (`SidebarToggle.tsx`, `sidebarStore.ts` 의 `anchor`, `AppShell.tsx`)
- 데스크톱 상단 검색창의 왼쪽 끝을 홈 추천 뉴스 맨 앞 신문 카드의 왼쪽 끝에 맞춤 — 카드 폭 식을 `--hero-card-w` CSS 변수로 빼서 캐러셀과 상단바가 공유, 좁은 화면에서는 로고와 겹치지 않게 최소 9rem (`index.css`, `NewspaperCarousel.tsx`, `AppShell.tsx`)

## feat: 메뉴 버튼을 화면 제목 아래로, 사이드바를 반투명 겹침으로 (2026-11-21)

### 추가

- `SidebarToggle` — 둥근 버튼 + 끝이 둥근 가로 막대 3개 아이콘. 모든 폭·모든 화면에서 제목 바로 아래에 둔다(홈 "추천 뉴스" 아래, `PageTitle` 아래, 기사 화면은 "← 홈으로" 옆) (`components/SidebarToggle.tsx`, `PageTitle.tsx`, `HomePage.tsx`, `ArticleReaderPage.tsx`)
- 사이드바 열림 상태 전역 스토어 (`lib/store/sidebarStore.ts`)

### 변경

- 왼쪽 사이드바를 본문을 미는 고정 컬럼에서 **본문 위에 겹치는 패널**로 — 배경은 반투명 + 흐림이고 오른쪽 끝으로 갈수록 점점 투명해져 아래 지면이 비쳐 보인다. 왼쪽에서 미끄러지며 열리고, 맨 위 메뉴 버튼·Esc·바깥 클릭·메뉴 링크·화면 이동으로 닫힌다 (`AppShell.tsx`, `Sidebar.tsx` 배경·테두리 제거)
- 메뉴 아이콘을 세로 막대에서 가로 막대로 (`Icon.tsx` 의 `sidebar`)

### 삭제

- 상단바 왼쪽의 사이드바 토글 버튼, 모바일 상단바 오른쪽 햄버거와 오른쪽 슬라이드 드로어 — 제목 아래 버튼 + 겹침 사이드바로 통합 (`AppShell.tsx`)

## feat: 왼쪽 사이드바 기본 접힘 + 토글 버튼, 추천 뉴스 지면 하단 페이드 (2026-11-21)

### 추가

- 상단바 왼쪽에 사이드바 접기·펼치기 버튼(둥근 버튼 + 끝이 둥근 세로 막대 3개 아이콘) — 데스크톱 전용, 모바일은 기존 오른쪽 햄버거 드로어 유지 (`AppShell.tsx`, `Icon.tsx` 의 `sidebar`)

### 변경

- 데스크톱 왼쪽 사이드바를 기본 접힘으로 — 펼치면 폭 0 → 224px 로 늘며 메뉴가 왼쪽에서 미끄러져 나타나고, 접힌 동안은 `inert` 로 포커스에서 제외 (`AppShell.tsx`)
- 추천 뉴스 하단의 빈 조작부 띠를 없애고 지면이 화면 아래 끝까지 이어지게 — 아래쪽 8rem 은 `mask-image` 로 점점 반투명해지며, "n / 5"·"전체 뉴스" 버튼은 그 위에 겹쳐 띄움 (`NewspaperCarousel.tsx`)

## fix: 스크랩 화면 카드 크기를 다른 화면과 통일 (2026-11-17, `0b9b3e2`)

### 수정

- 스크랩 화면 카드 크기를 다른 화면과 통일 — 화면 전체 폭 3열 그리드 → 뉴스 목록과 같은 가운데 정렬 폭(`Container lg`)의 한 줄 목록, 카드 여백·hover 스타일도 `ArticleCard` 와 동일하게 (`ScrapPage.tsx`)

## feat: 추천 뉴스 제목 축소, 오늘의 추천 번호 제거 (2026-11-17, `c872486`)

### 변경

- 추천 뉴스 신문 카드의 제호 "THE SAGE" 크기 축소 — 카드 폭의 17% → 8% (`NewspaperCarousel.tsx`)

### 삭제

- 신문 카드의 "오늘의 추천 N" 줄 — 발행 정보 줄 바로 아래 이중선이 오도록 정리, 쓰지 않게 된 `issue` prop 제거 (`NewspaperCarousel.tsx`)

## feat: 기존 테마를 표준 웹 배경 색상으로 변경 (2026-11-15, `8d0e614`)

### 변경

- 매거진(기본) 테마 배경을 톤온톤 종이색에서 표준 웹 배경으로 — 바탕 연회색 `#F7F8FA`, 보조 바탕 `#F1F3F5`, 카드·위젯 흰색 `#FFFFFF`, 구분선 회색 `#E5E7EB`. 버튼·활성 메뉴의 에스프레소 브라운과 등락색은 그대로 (`index.css`)
- 매거진 테마의 옅은 강조색(`primary-50/100/200`)을 베이지에서 중립 회색으로 — 사이드바 hover 채움·탭/알림 hover·학습 배지가 새 배경과 어울리도록 (`index.css`)
- 다크 테마를 초록빛 어두운 톤에서 표준 다크 모드 중립 회색으로 — 바탕 `#121212`, 보조 바탕 `#181818`, 카드 `#1E1E1E`, 구분선 `#333333`, 본문 `#ECECEC`·보조 글자 `#A3A3A3`/`#8C8C8C`, 옅은 강조색도 회색. 브랜드 그린·등락색은 그대로 (`index.css`)
- 설정 화면의 매거진 모드 설명 문구를 새 배경에 맞게 수정 (`SettingsPage.tsx`)

## chore: 포트폴리오 제거, 그라데이션 제거, 사이드바 hover 애니메이션 (2026-11-14, `f8eec9e`)

### 추가

- 왼쪽 사이드바 메뉴 hover·키보드 포커스 시 배경이 왼쪽에서 차오르는 애니메이션 (`Sidebar.tsx`)

### 변경

- 그라데이션 전면 제거 — 로고 마크·favicon 단색, 추천 뉴스 하단 조작부의 페이드 제거(조작부를 지면 아래로 분리), 미사용 `gradient-nature` 삭제 (`Logo.tsx`, `public/favicon.svg`, `NewspaperCarousel.tsx`, `tailwind.config.js`, `index.css` 의 `--color-logo`)

### 삭제

- **포트폴리오 기능 전체** — 사이드바 메뉴, `/portfolio` 라우트, `features/portfolio/`(페이지·차트·mock 보유 종목·시세·지표 계산), `types/portfolio.ts`, `Icon` 의 `portfolio` 아이콘
- 온보딩 3번째 슬라이드·알림 mock 문구에서 포트폴리오 언급 제거(→ 관심 종목)

### 수정

- 앱 버전 표기 0.1.0 → 0.4.0 — `npm version` 을 루트에서만 올려 `frontend/package.json` 이 그대로였음
- macOS 동기화가 만든 `* 2.ts(x)` 중복 파일 16개 삭제(커밋된 적 없음)

## fix: 소개 페이지 UI 수정 (2026-11-13, `668f337`)

### 추가

- 화면 이동 시 맨 위에서 시작 — `components/ScrollToTop.tsx`(뒤로/앞으로 가기는 이전 위치 유지)

### 변경

- 서비스 소개(`/about`)는 화면 테마와 상관없이 항상 브랜드 그린(라이트) 팔레트 — 로고·버튼 포함. `.theme-light` 클래스(`index.css`, `AboutPage.tsx`)
- "지금 시작하기" 버튼 — 그림자 제거(단색), 로그인 상태면 홈 맨 위(추천 뉴스)로 이동 (`CtaSection.tsx`)

## chore: CHANGELOG 를 docs/ 로 이동, docs 는 CHANGELOG 만 공개 (2026-11-13)

### 변경

- `CHANGELOG.md` 를 루트에서 `docs/CHANGELOG.md` 로 이동 (`CLAUDE.md` 규칙의 경로도 갱신)
- `.gitignore` — `docs/` 전체 무시 → `docs/*` + `!docs/CHANGELOG.md` 로 바꿔 `docs/` 안에서는 CHANGELOG 만 GitHub 에 올린다. PLAN·스프린트 백로그·백엔드 가이드는 계속 로컬 전용

## feat: 홈 매거진 개편, 학습 루프, UI 접근성·반응형 정리 (2026-11-13)

브랜치 `fix/ui-a11y-priority`.

### 추가

- **매거진 테마(기본값)** — 종이색 배경 + 잉크 브라운. 설정의 화면 테마가 매거진 · 라이트 · 다크 3종이 됨 (`index.css`, `themeStore.ts`, `SettingsPage.tsx`)
- **추천 뉴스 원형 캐러셀** — 신문 1면처럼 조판한 카드가 원호를 따라 무한 회전. 버튼 · 방향키 · 드래그 · 옆 장 클릭으로 넘김. 추천 기사 3 → 5개 (`features/home/NewspaperCarousel.tsx`, `recommend.ts`)
- **홈 2단 스크롤 전환** — 추천 뉴스(첫 화면) ↔ 전체 뉴스를 휠 한 번·버튼으로 부드럽게 이동 (`features/home/useSectionSnap.ts`)
- **학습 루프** — 용어 숙련도 3단계(처음 봄 · 익히는 중 · 마스터), 오늘의 목표 + 연속 학습, 레벨업 제안 배너 (`lib/store/learningStore.ts`, `features/learning/`)
- **우측 바 접힘** — 홈에서 추천 뉴스를 보는 동안 우측 바를 접어 캐러셀이 그 폭까지 쓰고, 전체 뉴스로 내려가거나 기사를 열면 튀어나옴. 우측 바는 sticky 로 스크롤을 따라옴 (`AppShell.tsx`, `RightBar.tsx`, `lib/store/homeViewStore.ts`)
- **스프린트 백로그 문서** — `docs/SPRINT_BACKLOG.md` (PLAN.md §14 백엔드 15일 플랜을 옮기고 진행 상태 표기). `docs/` 는 `.gitignore` 에 등록된 로컬 전용 문서
- **공용 아이콘 세트** — 채움형(filled) 한 가지 스타일의 `components/Icon.tsx`
- **다이얼로그 공용 훅** — Esc 닫기 · 포커스 이동/가두기/복귀 · 배경 스크롤 잠금 (`lib/useDialog.ts`), 미디어쿼리 훅 (`lib/useMediaQuery.ts`)
- 모바일·태블릿(<lg) 홈 하단 "내 학습 도구" 위젯 섹션, 온보딩 "건너뛰기" 버튼
- `on-primary` 색 토큰(primary 배경 위 글자색)

### 리팩토링

- 날짜·금액·등락률 포매터를 `lib/format.ts` 로 통합(7개 파일에 흩어져 있던 복사본 제거)
- 투자 이해도 표기를 `lib/levels.ts` 한 곳으로 통일 — 단어장(입문/중급/고급)·소개 페이지(초보/중급/고급)도 설정과 같은 기초/성장/심화로
- 진행 막대 `components/ui/ProgressBar.tsx`, 상단바 검색 입력 `SearchField`(AppShell) 로 중복 제거
- 상단바 높이를 CSS 변수 `--header-h` 로 — sticky 위치·화면 높이 계산에 흩어져 있던 65/77/97/125px 제거
- 최신순 기사 목록을 한 번만 정렬(`seedArticlesByLatest`), 추천 목록 `useMemo`, 신문 카드 `memo`, 스크롤 핸들러 프레임당 1회로 제한
- `min-h-screen` → `min-h-dvh`(모바일 주소창 높이 변화 대응)

### 변경

- 색 토큰 `danger` 추가 — 오류 문구·필수 표시·삭제·알림 배지·AI 고지에 쓰던 등락색(`rise`)을 분리. `primary-200` 추가(하이라이트 용어 hover 가 동작하지 않던 문제 해결)
- 접근성 — 본문 바로가기 링크, 폼 오류 `role="alert"`, 로그인 입력칸 `autocomplete`, 검색창 접근성 이름, 삭제 버튼 24 → 32px, 10~11px 글자를 12px 로, 모든 버튼·링크 누름 피드백
- 캐러셀 넘김 화살표를 무대 양 끝의 < > 모양으로
- 추천 뉴스 첫 화면이 상단바·왼쪽 사이드바를 뺀 화면 전체를 사용(좌우·위 여백 제거)
- 아이콘 전면 교체 — 선형 SVG·이모지(📖 🔍 📌 ⚠️ 👉 ✕)를 채움형 아이콘으로 통일. `NavIcon.tsx` 삭제
- 용어 설명 패널 — 사이드 패널 전환 기준 `md` → `lg`, 폭 320 → 384px, 열려 있는 동안 본문 여백 확보
- 포트폴리오 보유 종목 — <lg 에서 표 대신 종목별 카드
- 알림 드롭다운 — 모바일에서 화면 폭에 맞춘 고정 위치
- 색 토큰 조정(라이트: primary-600/700 · muted · subtle · rise · fall, 다크: subtle) — WCAG AA(4.5:1) 대비 확보
- 모바일 "오늘의 목표" 위젯 위치 — 전체 뉴스 위
- 우측 바가 기사 리더 화면에도 표시됨(기존: 홈 전용)
- 상단바·왼쪽 사이드바를 스크롤해도 고정(sticky). 사이드바 메뉴 버튼 높이 36 → 54px, 글자·아이콘 한 단계 확대
- 캐러셀 넘김 버튼 — 하단 둥근 버튼 → 가운데 장 양옆의 화살표

### 수정

- 용어 패널이 기사 본문 오른쪽을 가리던 문제
- 모달·드로어·패널·드롭다운이 Esc 로 닫히지 않고 포커스가 이동하지 않던 문제
- 모달이 열려 있어도 뒤 페이지가 스크롤되던 문제
- 모바일 입력칸(16px 미만) 포커스 시 iOS 자동 확대
- 모바일 알림 드롭다운이 화면 왼쪽 밖으로 잘리던 문제
- 저장된 화면 테마가 설정 화면에 들어가야만 적용되던 문제
