from fastapi import APIRouter, HTTPException
from backend.models.schemas import ConvertRequest, ConvertResponse
from backend.services.tone_converter import convert_tone_service

router = APIRouter()

@router.post(
    "/convert", 
    response_model=ConvertResponse,
    summary="비즈니스 말투 변환 API",
    description="입력한 한국어 원문을 선택한 대상(상사, 타팀 동료, 고객, 팀내 동료)에 적합한 비즈니스 톤앤매너로 AI(Upstage Solar-Pro3)를 활용하여 변환합니다.",
    responses={
        200: {
            "description": "성공적으로 변환된 텍스트 반환",
            "content": {
                "application/json": {
                    "example": {
                        "converted_text": "안녕하세요. 보고서 제출 일정과 관련하여 말씀드립니다. 예상치 못한 사정으로 내일까지 제출이 어려울 것 같습니다.",
                        "target_audience": "boss",
                        "original_text": "내일까지 보고서 제출 어려울 것 같음"
                    }
                }
            }
        },
        400: {"description": "잘못된 오디언스 타입(target_audience) 전달"},
        422: {"description": "필수 텍스트(text) 파라미터 누락 또는 빈 값 전달"},
        500: {"description": "Upstage AI API 연동 실패 또는 서버 내부 오류"}
    }
)
async def convert_tone_endpoint(request: ConvertRequest):
    """
    텍스트를 대상 오디언스에 맞게 비즈니스 톤앤매너로 변환하는 API 엔드포인트
    """
    if not request.text.strip():
        raise HTTPException(status_code=422, detail="text 필드는 필수이며 비어 있을 수 없습니다.")
        
    try:
        converted_text = convert_tone_service(
            text=request.text, 
            target_audience=request.target_audience
        )
        return ConvertResponse(
            converted_text=converted_text,
            target_audience=request.target_audience,
            original_text=request.text
        )
    except HTTPException as he:
        raise he
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"톤 변환 API 처리 중 예기치 않은 서버 오류가 발생했습니다. 원인: {str(e)}"
        )
