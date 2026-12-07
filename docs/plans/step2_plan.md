# STEP 2. 백엔드 구현 계획

> 기준 문서: `PRD_업무말투변환기.md` (섹션 2, 5, 6, 7, 8)

## 1. 사전 조사 결과 (PRD 원칙 2 적용)

설치된 `langchain-upstage==0.7.7`의 `ChatUpstage` 소스 및 Upstage 공식 문서를 확인한 결과는 다음과 같습니다.

- **클래스 및 상속**: `ChatUpstage`는 `BaseChatOpenAI`를 상속하며, 환경 변수 `UPSTAGE_API_KEY`와 `UPSTAGE_API_BASE`(기본값 `https://api.upstage.ai/v1/solar`)를 자동으로 읽습니다.
- **모델 식별자**: Upstage 공식 API의 Solar Pro 4 모델 식별자는 소문자 **`solar-pro4`**입니다. (PRD 내 `solar-Pro4` 표기는 대문자 오기 가능성이 있어 `solar-pro4`로 적용합니다.)
- **호출 방식**: `ChatPromptTemplate.from_messages([("system", ...), ("human", "{text}")]) | ChatUpstage(model="solar-pro4")` 체인으로 호출하고 `response.content`를 추출합니다.

---

## 2. 세부 구현 단계

### 단계 1: `backend/models/schemas.py` 작성
- `TargetAudience = Literal["boss", "colleague", "client", "team"]` 정의
- `ConvertRequest(BaseModel)`:
  - `text`: 1자 이상 필수 문자열 (공백만 입력된 경우에도 `422` 유효성 오류 반환)
  - `target_audience`: `TargetAudience`
- `ConvertResponse(BaseModel)`:
  - `converted_text: str`
  - `target_audience: TargetAudience`
  - `original_text: str`
- `HealthResponse(BaseModel)`:
  - `status: str = "ok"`

### 단계 2: `backend/prompts/templates.py` 작성
- PRD 섹션 5의 수신 대상 4종(`boss`, `colleague`, `client`, `team`)별 시스템 프롬프트 `PROMPTS` 딕셔너리 정의
- 원문 사실을 유지하면서 변환된 메시지만 깔끔하게 반환하도록 지시문 구성

### 단계 3: `backend/services/tone_converter.py` 작성
- `python-dotenv`의 `load_dotenv()`로 프로젝트 루트 `.env`의 `UPSTAGE_API_KEY` 로드 (내용 출력 금지)
- `ChatUpstage(model="solar-pro4")` 및 `ChatPromptTemplate`으로 말투 변환 함수 `convert_tone(text, target_audience)` 구현

### 단계 4: `backend/routers/convert.py` 작성
- `APIRouter`로 `POST /convert` 라우트 구현 (`main.py`에서 `/api` prefix로 등록 → `POST /api/convert`)
- `ConvertRequest` → `convert_tone()` 호출 → `ConvertResponse` 반환
- LLM API 호출 실패 시 PRD 섹션 7 명세에 따라 `500` 상태 코드와 `"LLM API 호출 중 오류가 발생했습니다."` 반환

### 단계 5: `backend/main.py` 작성
- `FastAPI` 앱 생성 (Swagger UI `/docs` 기본 제공)
- `CORSMiddleware` 설정 (`allow_origins=["*"]`, `allow_methods=["*"]`, `allow_headers=["*"]`)
- `GET /health` 엔드포인트 (`{"status": "ok"}`) 구현
- `convert.router` 등록 (`prefix="/api"`)
- Static Page(`frontend/index.html`) 라우팅 구성 (`frontend/` 정적 자산 및 `/` 접속 시 `index.html` 서빙, STEP 3 이전 파일 미존재 시에도 앱 기동에 영향 없도록 안전 처리)

### 단계 6: 로컬 서버 기동 및 API 검증
- `backend` 디렉토리 기준으로 `uvicorn main:app --port 8000` 기동 후 다음 항목 검증:
  1. `GET /health` → `200 OK`, `{"status": "ok"}`
  2. `GET /docs` → `200 OK` (Swagger UI 접근 확인)
  3. `POST /api/convert` 잘못된 요청(빈 `text`, 미허용 `target_audience`) → `422`
  4. `POST /api/convert` 정상 요청 → `200 OK` 및 변환 결과 확인

---

## 3. 범위 및 보안 준수 사항
- `.env` 파일은 조회·출력·수정하지 않으며, 런타임에 `load_dotenv()`로만 참조합니다.
- 로그인, 이력 저장(DB), 에러 재시도 로직 등 PRD 섹션 4의 제외 기능은 구현하지 않습니다.
- 프론트엔드(`index.html`, `style.css`, `app.js`) 구현은 STEP 3에서 진행합니다.
