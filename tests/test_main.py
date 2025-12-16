"""
FastAPI1 測試套件
"""

import sys
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

# 加入父目錄到路徑，以便導入 main 模組
sys.path.insert(0, str(Path(__file__).parent.parent))

from main import app

client = TestClient(app)


@pytest.fixture
def test_client():
    """提供測試用的應用程式客戶端"""
    return TestClient(app)


class TestRoot:
    """根路徑端點測試"""

    def test_root_endpoint(self):
        """測試根路徑回應"""
        response = client.get("/")
        assert response.status_code == 200
        assert response.json()["message"] == "Welcome to FastAPI1"
        assert response.json()["version"] == "0.1.0"


class TestHealth:
    """健康檢查端點測試"""

    def test_health_check_endpoint(self):
        """測試健康檢查回應"""
        response = client.get("/health")
        assert response.status_code == 200
        assert response.json()["status"] == "healthy"


class TestOpenAPI:
    """OpenAPI 文件測試"""

    def test_openapi_schema(self):
        """測試 OpenAPI 架構可用"""
        response = client.get("/openapi.json")
        assert response.status_code == 200
        assert response.json()["info"]["title"] == "FastAPI1"

    def test_swagger_ui(self):
        """測試 Swagger UI 可用"""
        response = client.get("/docs")
        assert response.status_code == 200

    def test_redoc(self):
        """測試 ReDoc 可用"""
        response = client.get("/redoc")
        assert response.status_code == 200
