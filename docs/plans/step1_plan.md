# STEP 1. 환경 준비 구현 계획

> 기준 문서: `PRD_업무말투변환기.md` (섹션 6, 8, 부록)

## 1. 사전 점검 결과

| STEP 1 항목 | 현재 상태 | 비고 |
|---|---|---|
| 1. GitHub 레포지토리 생성 | 완료 | 로컬 `.git` 초기화 및 `origin` 원격 저장소 연결 확인됨 |
| 2. 디렉토리 구조 생성 | 미완료 | `backend/`, `frontend/` 하위 폴더 생성 필요 |
| 3. `.gitignore` 작성 | 일부 완료 | 현재 `.env`만 포함됨 → `.venv/`, `__pycache__/` 등 보완 필요 |
| 4. Upstage API 키 및 `.env` | 파일 존재 | 루트에 `.env` 존재 (보안 지침 §4-2에 따라 열람·수정하지 않음) |
| 5. `backend/requirements.txt` | 미완료 | 최신 버전 명시하여 생성 필요 |
| 6. `.venv` 생성 및 패키지 설치 | 미완료 | Python `3.15.2` 확인됨 (실제 실행 경로 사용 필요) |

---

## 2. 세부 실행 단계

### 단계 1: 디렉토리 구조 생성
PRD 섹션 6에 따라 다음 디렉토리를 생성합니다. (실제 소스 파일은 STEP 2~3에서 생성)
- `backend/routers`
- `backend/services`
- `backend/prompts`
- `backend/models`
- `frontend/css`
- `frontend/js`

### 단계 2: `.gitignore` 보완
기존 `.env` 항목을 유지하고 PRD 부록 및 Python 가상환경 관리를 위한 항목을 추가합니다.
```gitignore
.env
.venv/
__pycache__/
*.pyc
.DS_Store
node_modules/
```

### 단계 3: `backend/requirements.txt` 작성
현재 환경에 Context7 MCP가 연결되어 있지 않아 PyPI 공식 페이지 웹 검색으로 최신 버전을 확인했으며, 아래와 같이 명시합니다.
```text
fastapi==0.165.0
uvicorn==0.55.0
langchain==1.5.2
langchain-upstage==0.7.7
python-dotenv==1.2.4
pydantic==2.14.4
```
> 참고: 설치 대상 Python이 `3.15.2`이므로, 특정 패키지에서 Python 3.15 호환성/빌드 오류가 발생하면 즉시 중단하고 원인을 보고하겠습니다.

### 단계 4: `.venv` 가상환경 생성 및 패키지 설치 (주의 필요 작업)
- WindowsApps 별칭(`python`, `py`)이 시스템 접근 오류를 반환하므로, 확인된 Python `3.15.2` 실행 파일(`C:\Users\user\AppData\Local\Python\bin\python.exe`)을 사용해 `.venv`를 생성합니다.
- `.venv\Scripts\python.exe -m pip install -r backend\requirements.txt`로 의존성을 설치합니다.

### 단계 5: 환경 검증
- `.venv\Scripts\python.exe --version` 확인
- `.venv\Scripts\python.exe -m pip list`로 설치된 패키지 및 버전 확인
- `fastapi`, `uvicorn`, `langchain`, `langchain_upstage`, `dotenv`, `pydantic` 모듈 `import` 테스트 실행

---

## 3. 보안 및 범위 준수 사항
- `.env` 파일은 읽거나 출력하거나 수정하지 않습니다.
- `PRD_업무말투변환기.md`의 STEP 1 체크박스 업데이트 여부는 STEP 1 완료 후 확인합니다.
- STEP 2(백엔드 코드 작성) 및 STEP 3(프론트엔드 코드 작성)은 본 계획에 포함하지 않으며, STEP 1 검증 완료 후 별도 진행합니다.
