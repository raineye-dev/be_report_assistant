#!/usr/bin/env python3
import requests
import json

BASE_URL = "http://localhost:8000"

# 테스트 1: generated/temporary 엔드포인트 확인
print("=" * 60)
print("테스트 1: POST /api/reports/generated/temporary")
print("=" * 60)

payload = {
    "report_id": "test-uuid-12345",
    "generated_report": {
        "section_1": "Test content",
        "section_2": "More test content"
    }
}

try:
    response = requests.post(
        f"{BASE_URL}/api/reports/generated/temporary",
        json=payload,
        timeout=5
    )
    print(f"Status Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")
except Exception as e:
    print(f"❌ Error: {e}")

# 테스트 2: generated/confirm 엔드포인트 확인
print("\n" + "=" * 60)
print("테스트 2: POST /api/reports/generated/confirm")
print("=" * 60)

payload2 = {
    "report_id": "test-uuid-12345"
}

try:
    response = requests.post(
        f"{BASE_URL}/api/reports/generated/confirm",
        json=payload2,
        timeout=5
    )
    print(f"Status Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")
except Exception as e:
    print(f"❌ Error: {e}")

print("\n" + "=" * 60)
print("✅ 테스트 완료")
print("=" * 60)
