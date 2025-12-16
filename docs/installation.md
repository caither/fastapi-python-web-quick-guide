# 安裝指南

本文件說明如何安裝和設定 FastAPI1 專案。

## 系統需求

- Python 3.9 或更新版本
- pip 套件管理器（或 conda）
- 建議：虛擬環境（venv）

## 安裝步驟

### 推薦方式：Dev Container

Dev Container 可自動設定完整的開發環境。

#### 先決條件

- VS Code
- Docker（桌面版或伺服器版）
- [Dev Containers 擴充功能](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-containers)

#### 步驟

1. 使用 VS Code 開啟專案資料夾
2. 系統將自動偵測 `.devcontainer/devcontainer.json`
3. 點擊提示中的「Reopen in Container」或執行命令：
   ```bash
   Ctrl+Shift+P → Dev Containers: Open Folder in Container
   ```
4. VS Code 會自動構建容器並安裝所有依賴

容器構建完成後，所有工具均已可用：
- FastAPI CLI
- Uvicorn
- Pytest

### 替代方式：本地安裝

如不使用 Dev Container，可直接在本地安裝。

## 執行應用程式

### 開發模式

#### 使用 FastAPI CLI（推薦）

```bash
fastapi run main.py
```

此命令會自動使用 Uvicorn 並啟用自動重新載入。

#### 使用 Uvicorn

```bash
python -m uvicorn main:app --reload
```

#### 直接執行

```bash
python main.py
```

應用程式啟動後訪問：

- **API 根路徑**: http://127.0.0.1:8000
- **Swagger UI**: http://127.0.0.1:8000/docs
- **ReDoc**: http://127.0.0.1:8000/redoc

### 執行測試

```bash
pytest
```

詳細輸出：

```bash
pytest -v
```

帶涵蓋率報告：

```bash
pytest --cov=. --cov-report=html
```

測試報告將生成在 `htmlcov/index.html`。

## 故障排除

### 虛擬環境未啟動

確認您已正確執行啟動指令。檢查終端提示字元前是否出現 `(venv)`。

### 模組導入錯誤

確認 `requirements.txt` 中的所有依賴已正確安裝。重新執行：

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

## 後續步驟

安裝完成後，請參閱：
- [設定說明](configuration.md)
- [API 參考](api.md)
