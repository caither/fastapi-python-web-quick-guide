# FastAPI1

一個基於 FastAPI 框架的現代化 Web 應用程式。

## 快速開始

### 使用 Dev Container（推薦）

VS Code 中開啟此專案會自動提示開啟 Dev Container：

1. 確保已安裝 [Dev Containers 擴充功能](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-containers)
2. 開啟命令選單 (Ctrl+Shift+P)
3. 執行 **Dev Containers: Open Folder in Container**

容器將自動安裝所有依賴（FastAPI、Uvicorn、Pytest）。

### 本地安裝

**需求：** Python 3.9+

```bash
pip install -r requirements.txt
```

### 執行應用程式

#### 開發模式（Dev Container 或本地）

```bash
fastapi run main.py
```

或使用 Uvicorn：

```bash
python -m uvicorn main:app --reload
```

應用程式將在 `http://127.0.0.1:8000` 啟動。

#### 互動式文件

- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`

### 使用 VS Code Debug 功能

1. 按 **F5** 啟動調試
2. 選擇 **FastAPI 應用程式** 設定
3. 可在程式碼設置斷點進行調試
4. 調試日誌顯示在集成終端

詳見 [VS Code 設定指南](docs/vscode-setup.md)

### 執行測試

```bash
pytest
```

詳細測試結果：

```bash
pytest -v
```

涵蓋率報告：

```bash
pytest --cov=. --cov-report=html
```

## 功能

- RESTful API 設計
- 非同步請求處理
- 自動 API 文件（Swagger UI 與 ReDoc）
- 完整測試涵蓋
- Dev Container 支援

## 專案結構

```
fastapi1/
├── main.py                 # 主應用程式
├── requirements.txt       # Python 依賴
├── pytest.ini             # Pytest 配置
├── CHANGELOG.md           # 變更日誌
├── .devcontainer/         # Dev Container 配置
│   ├── devcontainer.json  # 容器規格
│   ├── setup.sh           # 初始化腳本
│   └── README.md          # Dev Container 說明
├── .vscode/               # VS Code 配置
│   ├── launch.json        # 調試配置
│   ├── settings.json      # 編輯器設定
│   ├── tasks.json         # 任務定義
│   └── DEBUG_QUICKSTART.md # 調試快速參考
├── tests/                 # 測試模組
│   ├── test_main.py       # 測試套件
│   └── README.md          # 測試文件
├── docs/                  # 文件集合
│   ├── installation.md    # 安裝指南
│   ├── configuration.md   # 設定說明
│   ├── api.md             # API 參考
│   ├── vscode-setup.md    # VS Code 偵錯設定
│   ├── Prompt-Output.md   # 輸出記錄
│   └── README.md          # 本檔案
└── README.md              # 本檔案
```

## 文件

詳細文件位於 `docs/` 資料夾：

- [安裝指南](docs/installation.md)
- [設定說明](docs/configuration.md)
- [API 參考](docs/api.md)
- [VS Code 設定指南](docs/vscode-setup.md)
- [測試文件](tests/README.md)

## 貢獻

歡迎提交 Issue 與 Pull Request。

## 參考資料

[Real Python - A Close Look at a FastAPI Example Application](https://realpython.com/fastapi-python-web-apis/)


## 授權

MIT License
