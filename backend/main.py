import sys
from pathlib import Path

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles

# 프로젝트 루트에서 실행(uvicorn backend.main:app)해도 내부 모듈 임포트가 동작하도록 보장
_BACKEND_DIR = Path(__file__).resolve().parent
if str(_BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(_BACKEND_DIR))

from models.schemas import HealthResponse
from routers import convert

_FRONTEND_DIR = _BACKEND_DIR.parent / "frontend"

app = FastAPI(
    title="업무 말투 변환기 API",
    description="수신 대상에 맞게 업무 메시지 말투를 변환하는 FastAPI 백엔드",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 배포 시 실제 프론트엔드 도메인으로 제한 권장
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(convert.router, prefix="/api")


@app.get("/health", response_model=HealthResponse, tags=["Health"])
async def health_check() -> HealthResponse:
    """서버 상태 확인 엔드포인트."""
    return HealthResponse(status="ok")


if (_FRONTEND_DIR / "css").is_dir():
    app.mount("/css", StaticFiles(directory=str(_FRONTEND_DIR / "css")), name="css")
if (_FRONTEND_DIR / "js").is_dir():
    app.mount("/js", StaticFiles(directory=str(_FRONTEND_DIR / "js")), name="js")


@app.get("/", include_in_schema=False)
async def serve_index():
    """프론트엔드 index.html 정적 페이지 라우팅."""
    index_path = _FRONTEND_DIR / "index.html"
    if index_path.is_file():
        return FileResponse(index_path)
    return JSONResponse(
        {
            "message": "Frontend index.html is not implemented yet. Visit /docs for Swagger UI."
        }
    )
