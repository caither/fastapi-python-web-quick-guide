# 變更日誌

所有變更記錄在本檔案中。

格式遵循 [Keep a Changelog](https://keepachangelog.com/zh-TW/) 規範。

## [未發布]

### Added
- 初始專案架構與文件框架
- 基礎 README.md
- 安裝與設定說明文件
- API 參考文件模板
- Dev Container 配置（Python 3.11、FastAPI、Uvicorn、Pytest）
- 初始應用程式 (`main.py`) 含根路徑與健康檢查端點
- 完整測試套件 (`test_main.py`) 使用 Pytest
- requirements.txt 依賴清單
- .devcontainer/ 配置與設定指南
- VS Code Run and Debug 設定 (.vscode/launch.json, .vscode/tasks.json)
- VS Code 設定指南文件 (docs/vscode-setup.md)
- 測試模組文件 (tests/README.md) - 包含測試執行指南、最佳實踐、常見問題

### Changed
- 測試模組整理：將 `test_main.py` 從根目錄移至專門的 `tests/` 資料夾
- 更新 `pytest.ini` 設定：`testpaths` 指向 `tests` 資料夾
- 更新測試導入路徑以適應新的目錄結構
- 增強 `.vscode/settings.json`：新增 Python 代碼格式化、import 組織、類型檢查設定
- 更新 README.md：新增 VS Code Debug 使用說明

### Fixed
- N/A

### Deprecated
- N/A

### Removed
- N/A

### Security
- N/A
