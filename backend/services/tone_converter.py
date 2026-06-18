import os
from dotenv import load_dotenv
from fastapi import HTTPException
from langchain_upstage import ChatUpstage
from langchain_core.prompts import ChatPromptTemplate
from backend.prompts.templates import PROMPTS

# .env 로드
load_dotenv()

# API Key 검증
UPSTAGE_API_KEY = os.getenv("UPSTAGE_API_KEY")
if not UPSTAGE_API_KEY:
    raise RuntimeError("UPSTAGE_API_KEY 환경변수가 설정되지 않았습니다. .env 파일을 확인해 주세요.")

# ChatUpstage LLM 초기화 (PRD 권장 모델: solar-pro3)
try:
    llm = ChatUpstage(model="solar-pro3", upstage_api_key=UPSTAGE_API_KEY)
except Exception as e:
    raise RuntimeError(f"ChatUpstage LLM 초기화 중 오류 발생: {str(e)}")

def convert_tone_service(text: str, target_audience: str) -> str:
    """
    원문 텍스트를 선택된 수신 대상의 비즈니스 톤앤매너로 변환합니다.
    """
    if target_audience not in PROMPTS:
        raise HTTPException(
            status_code=400, 
            detail=f"허용되지 않은 수신 대상입니다. ({', '.join(PROMPTS.keys())})"
        )

    system_prompt = PROMPTS[target_audience]
    
    # ChatPromptTemplate 구성
    prompt = ChatPromptTemplate.from_messages([
        ("system", system_prompt),
        ("human", "{text}")
    ])
    
    # LCEL 체인 생성
    chain = prompt | llm
    
    try:
        # LLM 호출
        response = chain.invoke({"text": text})
        # 줄바꿈이나 공백 등 앞뒤 공백 정리
        converted = response.content.strip()
        return converted
    except Exception as e:
        # 상세한 내부 에러 로깅은 프로덕션에서는 다르게 하겠으나, 여기서는 에러 메시지 분석을 위해 디테일하게 반환
        raise HTTPException(
            status_code=500,
            detail=f"LLM API 호출 중 오류가 발생했습니다. 원인: {str(e)}"
        )
