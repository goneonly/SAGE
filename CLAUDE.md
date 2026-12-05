# CLAUDE.md

> 코딩 규칙·명령어 전용 문서. 프로젝트 배경·아키텍처·로드맵은 [PLAN.md](docs/PLAN.md) 참고.

## 프로젝트

- **SAGE** — **미국 주식** 뉴스(영어)를 한국어 번역으로 보여 주고, 문장·용어를 클릭 한 번으로 사용자 레벨에 맞게 한국어로 paraphrase 해주는 학습 플랫폼. 기사마다 "원문 보기"로 영어 원문 전환, 뜻은 항상 한국어로 `한국어 (영어)` + 밑줄 + 뜻(PLAN.md §1-A).
- Frontend: `frontend/` — React + Vite + TypeScript + Tailwind CSS, 상태관리 Zustand(+TanStack Query 예정).
- Backend: FastAPI + SQLAlchemy + Alembic + PostgreSQL (PLAN.md §3, §4 참고). 아직 미착수 시 최신 상태는 실제 디렉토리로 확인.
- UI 문구는 전부 한국어. 컴포넌트/변수명은 영어.
- 글꼴은 전부 Pretendard(`font-sans`). 명조·모노 등 다른 글꼴 클래스(`font-serif`, `font-mono`)를 쓰지 않는다.
- 아이콘은 `frontend/src/components/Icon.tsx`의 채움형(filled) 세트만 쓴다 — 이모지나 선형 아이콘을 섞지 않는다. 필요한 아이콘이 없으면 같은 스타일로 거기에 추가한다.
- 디자인 토큰(PLAN.md §6): 브랜드 그린 `primary`와 증시 등락색 `rise`(상승/빨강)·`fall`(하락/파랑)은 반드시 분리 — 브랜드 색을 등락 의미로 쓰지 않는다.

## 명령어

```bash
cd frontend
npm run dev            # 개발 서버 (Vite)
npm run build           # tsc -b && vite build — PR 전 필수
npm run lint             # eslint
npm run format:check   # prettier --check
npm run format          # prettier --write
```

## 규칙

- 브랜치: `feat/`, `fix/`, `chore/` 접두사. `main` 직접 커밋 금지.
- 커밋 메시지: `feat: …` / `fix: …` / `chore: …`.
- 커밋마다 `docs/CHANGELOG.md` 맨 위에 항목을 추가한다 — 추가/변경/수정으로 나눠 무엇이 바뀌었는지와 관련 파일을 적고, 같은 커밋에 포함한다.
- 흐름: `git pull` → 브랜치 생성 → 구현 → `commit` → `push` → PR.
- 반응형 기준: Tailwind `md:`(768px) 분기점으로 데스크톱/모바일을 나눈다. 모바일 전용 UI(햄버거, 검색 아이콘 토글 등)는 `md:hidden`으로, 데스크톱 전용은 `hidden md:*`로 짝을 맞춘다.
- Tailwind 임의값(`ml-[10%]`, `mr-[82px]` 등)은 실험적 여백 조정에 한해 허용하되, 값을 확정하면 가능한 스케일 클래스(`ml-3` 등)로 정리한다.

## 금지

- `ANTHROPIC_API_KEY`를 프론트엔드 코드나 커밋에 절대 포함하지 않는다 — 백엔드 `.env`에만 존재(PLAN.md §3, §10).
- `.env`, `.env.local` 등 비밀값 파일을 커밋하지 않는다(`.gitignore`에 이미 등록됨). 실수 커밋 시 시크릿 로테이션 + `git filter-repo` 필요.
- 브랜드 그린(`primary`)을 상승/하락 의미로 쓰지 않는다 — 반드시 `rise`/`fall` 사용.
- 존재하지 않는 백엔드 엔드포인트를 가정한 프론트 코드를 작성하지 않는다 — `frontend/src/lib/api/`의 기존 mock 패턴을 따르거나 실제 라우터 확인 후 연동.

## 검증

PR 또는 작업 완료 전:

```bash
cd frontend && npx tsc -b && npm run lint && npm run format:check && npm test && npm run build
cd backend && .venv/bin/pytest -q          # DB 필요: docker start sage-db
cd backend && .venv/bin/python -m evals.run_paraphrase_eval --fixture evals/fixtures/sample_outputs.json
```

자동 장치(하네스·루프):
- CI — `frontend-ci`(타입·린트·포맷·단위 테스트·빌드), `backend-ci`(Postgres + 마이그레이션 왕복·`alembic check`·pytest·paraphrase 평가), `repo-guards`(PR 마다 CHANGELOG 변경 필수 — 예외는 `skip-changelog` 라벨, gitleaks·프론트 Anthropic 키·`.env` 커밋 차단, `font-serif`/`font-mono` 금지).
- Claude 훅(로컬 `.claude/settings.json`, gitignore) — `git push` 차단·그 외 git 은 확인, 파일 수정 직후 backend `.py` → pytest / frontend `.ts(x)` → tsc 자동 실행.
- paraphrase 프롬프트·모델을 바꾸면 평가(`evals/`)를 다시 돌려 통과율이 떨어지지 않았는지 본다.

UI가 걸린 변경은 Preview 도구로 실제 브라우저에서 동작을 확인한다(모바일 360px, 데스크톱 1280px 두 폭 모두 — `md:` 분기가 많으므로).
