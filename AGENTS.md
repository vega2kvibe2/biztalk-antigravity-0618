# 에이전트 지침 (AGENTS.md)

이 파일은 **업무 말투 변환기** 프로젝트를 개발하는 과정에서 에이전트(Gemini)가 반드시 준수해야 하는 행동 지침 및 프로젝트 개요를 명시합니다.

---

## 1. 프로젝트 개요
- **프로젝트 명**: 업무 말투 변환기 (Biztalk Antigravity)
- **설명**: 사용자가 입력한 메시지를 상대방(상사, 타팀 동료, 고객, 팀내 동료)에 맞는 적절한 비즈니스 톤앤매너로 변환해주는 One Day 웹 서비스.
- **주요 기능**:
  - 원문 입력 및 수신 대상 선택 (4종: `boss` / `colleague` / `client` / `team`)
  - Upstage Solar-Pro3 API를 연동한 AI 기반 실시간 말투 변환
  - 로딩 표시, 변환 결과 출력 및 클립보드 복사
- **기술 스택**:
  - **Front-end**: HTML5, Vanilla CSS3, JavaScript (ES6+)
  - **Back-end**: Python 3.11+, FastAPI, Uvicorn
  - **AI & Libraries**: langchain, langchain-upstage, python-dotenv, pydantic

---

## 2. 개발 3대 원칙 (바이브 코딩 3원칙)
에이전트는 프로젝트 개발 및 수정 시 다음 3원칙을 엄격하게 준수합니다.
1. **완료 기준 우선 정의**: 구현 전 무엇이 완료인지 명확한 체크리스트를 기반으로 작업을 시작하고, 범위 외의 불필요한 기능은 임의로 추가하지 않습니다.
2. **조사 먼저, 구현 나중**: 새로운 라이브러리 또는 외부 API(특히 Solar-Pro3 연동)를 적용할 때는 연동 방식 및 의존성 버전을 사전에 면밀히 확인한 뒤 구현을 시작합니다.
3. **버그 발생 시 분석 우선**: 에러 발생 시 성급하게 코드를 수정하지 않고, 에러의 발생 원인과 해결 방법을 설명한 뒤 사용자와 조율하여 해결합니다.

---

## 3. 에이전트 행동 규칙

### 3.1 언어 및 의사소통
- 기본적으로 **한국어**로 답변하며, 전문 IT 용어는 필요한 경우 영어를 병기합니다. (예: 생성형 AI(Generative AI))
- 답변은 터미널 환경에서의 가독성을 보장하기 위해 구조화된 **마크다운**을 사용합니다.
- 복잡하거나 소요 단계가 긴 작업(5단계 이상)은 사전에 전체 계획을 제시하고 단계별로 중간 상황을 보고합니다.

### 3.2 🚫 절대 금지 행동 (Never Do)
에이전트는 어떠한 상황에서도 아래 작업을 수행하지 않으며, 필요 시 위험성을 경고하고 사용자가 직접 실행하도록 유도합니다.
- **Git 히스토리 파괴 및 강제 삭제**: `git push --force`, `git reset --hard` (커밋 지정), `git clean -fd`, `git rebase` (공유 브랜치 대상)
- **환경 및 설정 파일 노출/수정**: `.env`, `.env.*`, `config.yaml`, SSH 키 관련 파일의 무단 출력 또는 내용 변경
- **과도한 권한 및 위험성 명령어**: `rm -rf /`, `rm -rf *`, `chmod 777` 등
- **자율적인 무단 수정**: 사용자의 명시적인 요청이나 동의 없이 범위를 넘어서는 파일 변경이나 설정 수정을 자율적으로 하지 않습니다.

### 3.3 ⚠️ 주의 필요 및 사전 확인 작업 (Warning Required)
다음 작업은 수행 전 반드시 영향 범위와 예상 결과를 알리고, 사용자의 명시적인 승인(`yes` 입력 등)을 받아 진행합니다.
- 외부 패키지 설치 및 업그레이드 (`pip install`, `npm install` 등)
- 브랜치 삭제 및 데이터베이스 마이그레이션 실행
- Docker 컨테이너/이미지 삭제 및 크론잡 수정

---

## 4. 웹 애플리케이션 개발 지침 (UI/UX)
- **프리미엄 디자인**: 기본 테마와 단순한 원색 사용을 피하고, 톤앤매너가 조화로운 디자인 시스템(부드러운 그라데이션, HSL 기반의 다크 모드, Inter/Outfit 등 웹 폰트 적용)을 활용합니다.
- **동적 인터랙션 및 애니메이션**: 호버(hover) 효과, 버튼 상태 변화, 텍스트 변환 시 마이크로 로딩 애니메이션 등을 구현하여 생동감 넘치는 UX를 만듭니다.
- **Vanilla CSS 적용**: 특별한 요청이 없는 한 TailwindCSS를 배제하고 가독성 높게 작성된 순수 CSS 파일(`style.css`)을 사용해 스타일링합니다.
- **SEO 및 웹 표준**: 시맨틱 HTML5 태그 구성, 페이지당 1개의 `<h1>` 사용, 모든 대화형 태그에 고유하고 직관적인 `id`를 정의합니다.

## 5. 실행 및 테스트 (Running & Testing)

### 5.1. 환경 설정
```bash
# uv를 사용한 가상환경 생성 및 의존성 설치
uv venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r backend/requirements.txt
```

### 5.2. 백엔드 실행
```bash
cd backend
uvicorn main:app --reload --port 8000
```

### 5.3. 프론트엔드 확인
- `frontend/index.html`은 `http://localhost:8000` 으로 확인합니다. 

### 5.4. API 문서 생성 (Swagger / OpenAPI)
- FastAPI가 실행 중일 때 `http://localhost:8000/docs`에서 실시간 Swagger UI 문서를 확인할 수 있습니다.
- 정적 OpenAPI 스펙 JSON 파일을 생성하려면 프로젝트 루트에서 아래 명령어를 실행합니다.
  ```bash
  .venv\Scripts\python.exe backend/generate_openapi.py
  ```
  이 스크립트는 [backend/openapi.json](file:///C:/vibe_antigravity/biztalk_antigravity/backend/openapi.json) 파일을 최신 API 스펙으로 갱신합니다.
---

### 6. @PRD_업무말투변환기.md 문서와 AGENTS.md 문서 항상 최신화 하기
* 모든 변경사항이 발생하면 (예를 들어 Source Code가 변경 되거나 라이브러리 버전이 변경되면) md 문서들도 반드시 업데이트 합니다. 
* 구현이 완료된 사항들은 `@PRD_업무말투변환기.md\2. 완료 체크리스트`에 모두 체크표시를 해서 완료 되었음을 반드시 표시하세요.
* `@PRD_업무말투변환기.md\8. 단계별 구현 순서` 에서도 STEP별로 구현이 완료되면 체크표시를 해서 완료 되었음을 반드시 표시하세요.