import json
import os
import sys

# 프로젝트 루트 경로를 sys.path에 추가하여 backend 패키지 임포트 가능하도록 설정
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from backend.main import app

def generate_spec():
    # OpenAPI 스키마 강제 로드
    openapi_schema = app.openapi()
    
    # backend 디렉토리에 openapi.json 저장
    output_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "openapi.json")
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(openapi_schema, f, indent=2, ensure_ascii=False)
    print(f"OpenAPI documentation successfully generated at: {output_path}")

if __name__ == "__main__":
    generate_spec()
