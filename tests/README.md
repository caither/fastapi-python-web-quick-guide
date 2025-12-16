# 測試模組 (tests/)

本資料夾包含 FastAPI1 專案的單位測試和集成測試。

## 概述

- **測試框架**: [Pytest](https://pytest.org/) 8.0.0
- **API 測試客戶端**: [TestClient](https://fastapi.tiangolo.com/advanced/async-tests/) (FastAPI 內建)
- **非同步測試支援**: pytest-asyncio 23.3.0
- **測試覆蓋**: 當前涵蓋所有主要端點

## 測試檔案結構

```
tests/
├── test_main.py         # 主應用程式測試
└── README.md            # 本檔案
```

## 測試內容

### test_main.py

包含三個主要測試類別：

#### 1. TestRoot (根路徑端點測試)

測試應用程式的根路徑 (`GET /`)：

```python
def test_root_endpoint(self):
    """測試根路徑回應"""
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["message"] == "Welcome to FastAPI1"
    assert response.json()["version"] == "0.1.0"
```

驗證項目：
- HTTP 狀態碼為 200
- 回應包含正確的歡迎訊息
- API 版本正確

#### 2. TestHealth (健康檢查端點測試)

測試健康檢查端點 (`GET /health`)：

```python
def test_health_check_endpoint(self):
    """測試健康檢查回應"""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"
```

驗證項目：
- 健康檢查端點正確回應
- 系統狀態為 "healthy"

#### 3. TestOpenAPI (OpenAPI 文件測試)

測試自動 API 文件的可用性：

```python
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
```

驗證項目：
- OpenAPI 架構文件可存取
- Swagger UI 界面可用
- ReDoc 界面可用

## 執行測試

### 執行所有測試

```bash
pytest
```

或使用 VS Code Debug 功能（按 F5 後選擇 "Pytest 測試"）。

### 執行詳細輸出

```bash
pytest -v
```

輸出示例：
```
tests/test_main.py::TestRoot::test_root_endpoint PASSED
tests/test_main.py::TestHealth::test_health_check_endpoint PASSED
tests/test_main.py::TestOpenAPI::test_openapi_schema PASSED
tests/test_main.py::TestOpenAPI::test_swagger_ui PASSED
tests/test_main.py::TestOpenAPI::test_redoc PASSED
```

### 執行特定測試類別

```bash
pytest tests/test_main.py::TestRoot -v
```

### 執行特定測試函數

```bash
pytest tests/test_main.py::TestRoot::test_root_endpoint -v
```

### 生成涵蓋率報告

```bash
pytest --cov=. --cov-report=html
```

涵蓋率報告將生成在 `htmlcov/index.html`。

### 執行測試並顯示打印輸出

```bash
pytest -v -s
```

### 執行測試並停在第一個失敗

```bash
pytest -x
```

## 測試配置

### pytest.ini

測試配置定義在 [pytest.ini](../pytest.ini)：

```ini
[pytest]
addopts = -v
testpaths = tests
python_files = test_*.py
python_functions = test_*
python_classes = Test*
```

**配置說明：**
- `addopts = -v`: 默認使用詳細模式
- `testpaths = tests`: 僅掃描 tests/ 目錄
- `python_files = test_*.py`: 測試文件命名規範
- `python_functions = test_*`: 測試函數以 `test_` 開頭
- `python_classes = Test*`: 測試類別以 `Test` 開頭

## 使用 TestClient

### 基本用法

```python
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

# GET 請求
response = client.get("/")
assert response.status_code == 200

# POST 請求
response = client.post("/items/", json={"name": "item"})

# 帶查詢參數的請求
response = client.get("/items/?skip=0&limit=10")

# 帶認證的請求
response = client.get("/protected/", headers={"Authorization": "Bearer token"})
```

### Fixture 使用

```python
@pytest.fixture
def test_client():
    """提供測試用的應用程式客戶端"""
    return TestClient(app)

def test_something(test_client):
    response = test_client.get("/")
    assert response.status_code == 200
```

## 測試最佳實踐

### 1. 測試組織

- 按端點或功能模塊組織測試類別
- 每個類別專注於一個主要功能
- 使用清晰的命名約定

### 2. 測試命名

```python
# ❌ 不佳
def test_it():
    pass

# ✓ 良好
def test_api_endpoint_returns_200_with_valid_input():
    pass
```

### 3. 測試獨立性

- 每個測試應獨立運行，不依賴其他測試
- 不共享全局狀態
- 使用 fixture 共享設置代碼

### 4. 斷言清晰

```python
# ❌ 不佳
assert response.json()

# ✓ 良好
assert response.status_code == 200
assert "message" in response.json()
assert response.json()["version"] == "0.1.0"
```

### 5. 測試文檔

```python
def test_root_endpoint(self):
    """測試根路徑回應

    驗證項目：
    - 狀態碼為 200
    - 包含歡迎訊息
    - 版本號正確
    """
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["message"] == "Welcome to FastAPI1"
```

## 添加新測試

### 步驟

1. 在 `test_main.py` 或建立新的 `test_*.py` 檔案
2. 導入必要的模組
3. 定義測試類別或測試函數
4. 編寫斷言驗證

### 示例

```python
class TestNewFeature:
    """新功能測試"""

    def test_new_endpoint(self):
        """測試新端點"""
        response = client.get("/new")
        assert response.status_code == 200
        assert response.json()["feature"] == "enabled"
```

5. 執行測試驗證
6. 確保涵蓋率達到期望水平

## 調試測試

### 在 VS Code 中調試

1. 打開 Run and Debug 檢視 (Ctrl+Shift+D)
2. 選擇 **Pytest 測試**
3. 按 F5 啟動
4. 在測試代碼設置斷點

### 使用 print 調試

```python
def test_something(self):
    response = client.get("/")
    print(f"Response: {response.json()}")  # 使用 pytest -v -s 查看
    assert response.status_code == 200
```

### 使用 pdb 調試

```python
def test_something(self):
    response = client.get("/")
    import pdb; pdb.set_trace()  # 程式將暫停於此
    assert response.status_code == 200
```

執行: `pytest -s` (需要互動式終端)

## 常見問題

**Q: 測試執行時出現 "ModuleNotFoundError: No module named 'main'"**

A: 確保 pytest 從專案根目錄執行，或檢查 `test_main.py` 中的 `sys.path.insert()` 設置。

**Q: 如何測試異步函數？**

A: 使用 `pytest-asyncio`：
```python
@pytest.mark.asyncio
async def test_async_function():
    result = await some_async_function()
    assert result is not None
```

**Q: 如何跳過某個測試？**

A: 使用 `@pytest.mark.skip` 裝飾器：
```python
@pytest.mark.skip(reason="not implemented yet")
def test_future_feature():
    pass
```

**Q: 如何在測試間共享數據庫連接？**

A: 使用 fixture scope：
```python
@pytest.fixture(scope="session")
def db():
    # 設置
    yield connection
    # 清理
```

## 相關文件

- [README.md](../README.md) - 專案主文件
- [pytest.ini](../pytest.ini) - Pytest 配置
- [docs/vscode-setup.md](../docs/vscode-setup.md) - VS Code 調試指南
- [CHANGELOG.md](../CHANGELOG.md) - 變更日誌

## 進一步學習

- [Pytest 官方文件](https://docs.pytest.org/)
- [FastAPI 測試文件](https://fastapi.tiangolo.com/advanced/testing/)
- [TestClient 文件](https://starlette.io/testclient/)
