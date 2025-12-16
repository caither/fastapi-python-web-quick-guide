# FastAPI1 Dev Container

此目錄包含 Dev Container 的配置。

## 檔案說明

- **devcontainer.json** - Dev Container 規格，定義容器映像、擴充功能、設定
- **setup.sh** - 初始化腳本，用於驗證安裝

## 快速開始

### VS Code 中開啟 Dev Container

1. 安裝 **Dev Containers** 擴充功能
2. 開啟 VS Code 命令選單 (Ctrl+Shift+P)
3. 搜尋並執行 **Dev Containers: Open Folder in Container**
4. 選擇專案根目錄

容器將自動構建並安裝所有依賴。

### 手動構建

```bash
# 在容器中執行設定腳本
bash .devcontainer/setup.sh
```

## 環境詳情

- **基礎映像**: Python 3.11 (Debian Bullseye)
- **主要依賴**:
  - FastAPI 0.115.0 (含 Uvicorn、FastAPI CLI)
  - Pytest 8.0.0 (含非同步支援)
- **VS Code 擴充**:
  - Python
  - Pylance
  - Debugpy
  - Ruff

## 已安裝的工具

運行容器後，以下工具可用：

```bash
fastapi --help          # FastAPI CLI 工具
uvicorn --help          # ASGI 伺服器
pytest --help           # 測試框架
python -m pip --help    # 套件管理器
```

## 開發工作流程

1. **啟動伺服器**:
   ```bash
   fastapi run main.py
   ```

2. **運行測試**:
   ```bash
   pytest
   ```

3. **檢查程式碼**:
   ```bash
   ruff check .
   ruff format .
   ```

## 下一步

參考主 [README.md](../README.md) 了解更多專案資訊。
