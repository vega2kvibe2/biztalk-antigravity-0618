import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from backend.routers import convert

app = FastAPI(
    title="업무 말투 변환기 API",
    description="Upstage Solar-Pro3 LLM을 사용해 비즈니스 톤앤매너로 문장을 변환해 주는 API 서버",
    version="1.0.0"
)

# CORS 설정
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 개발 단계에서는 모든 오리진 허용
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Health Check 엔드포인트
@app.get(
    "/health",
    summary="서버 헬스 체크",
    description="서버가 정상적으로 기동 중인지 확인합니다.",
    responses={
        200: {
            "description": "서버가 정상 작동 중임",
            "content": {
                "application/json": {
                    "example": {"status": "ok"}
                }
            }
        }
    }
)
async def health_check():
    return {"status": "ok"}

# API 라우터 등록
app.include_router(convert.router, prefix="/api")

# 정적 파일 서빙 설정 (프론트엔드 서빙)
# main.py 파일의 상위 폴더(backend)와 같은 레벨의 frontend 폴더 절대 경로 추출
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FRONTEND_DIR = os.path.join(BASE_DIR, "frontend")

# frontend 디렉토리가 존재하지 않는 경우 자동 생성 (오류 방지)
if not os.path.exists(FRONTEND_DIR):
    os.makedirs(FRONTEND_DIR)

# index.html이 로드될 수 있도록 html=True 설정
# API 라우팅보다 아래에 마운트해야 API 호출이 차단되지 않습니다.
app.mount("/", StaticFiles(directory=FRONTEND_DIR, html=True), name="frontend")
