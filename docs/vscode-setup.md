# VS Code Run and Debug 設定指南

本文件說明如何使用 VS Code 的 Run and Debug 功能來開發和測試 FastAPI 應用程式。

## 快速開始

### 1. 啟動 FastAPI 應用程式

按 **F5** 或透過以下步驟：
1. 開啟 Run and Debug 檢視（Ctrl+Shift+D）
2. 選擇 **FastAPI 應用程式** 設定
3. 按 **開始偵錯** 按鈕（綠色三角形）

應用程式將在 `http://127.0.0.1:8000` 啟動。

### 2. 訪問 API 文件

- **Swagger UI**: http://127.0.0.1:8000/docs
- **ReDoc**: http://127.0.0.1:8000/redoc

### 3. 設置斷點進行調試

1. 在程式碼中點擊行號左側，設置紅色斷點
2. 啟動調試時，程式執行會在斷點處暫停
3. 使用調試工具欄檢查變數、逐步執行程式碼

## 可用的執行設定

### Launch Configurations（按 F5 觸發）

| 設定名稱 | 描述 | 用途 |
|---------|------|------|
| **FastAPI 應用程式** | 開發模式，啟用自動重新載入 | 本地開發與調試 |
| **FastAPI 應用程式（生產模式）** | 多進程生產設定 | 測試生產環境行為 |
| **Pytest 測試** | 執行測試套件 | 運行單位測試 |
| **Pytest 測試（涵蓋率報告）** | 生成涵蓋率分析 | 檢查測試覆蓋率 |

## 可用的 Tasks（Ctrl+Shift+` 打開終端，或透過命令選單）

### 執行 Task

按 `Ctrl+Shift+P` 打開命令選單，輸入 `Run Task` 查看所有可用任務。

| 任務名稱 | 快捷鍵 | 說明 |
|---------|--------|------|
| **FastAPI: 開發模式** | - | 後台啟動 FastAPI 服務器 |
| **Pytest: 執行所有測試** | - | 運行所有測試並顯示結果 |
| **Pytest: 測試涵蓋率** | - | 生成 HTML 涵蓋率報告 |
| **格式化: Black** | - | 使用 Black 格式化 Python 代碼 |
| **Linting: Ruff** | - | 運行 Ruff 檢查代碼問題 |

## 調試技巧

### 條件斷點

1. 右鍵點擊斷點
2. 選擇 **Edit Breakpoint**
3. 輸入條件（例如 `id == 5`）
4. 僅在條件為真時暫停執行

### 監視表達式

1. 在 **Watch** 檢視中點擊 **+** 添加監視
2. 輸入任何有效的 Python 表達式
3. 調試時實時查看表達式的值

### Debug Console

在 **Debug Console** 中可以：
- 查看應用程式的 `print()` 輸出
- 檢查異常堆疊跟蹤
- 直接執行 Python 表達式

### 不同配置間切換

在 Run and Debug 檢視的頂部下拉菜單中選擇不同的執行設定。

## 常見設定調整

### 修改監聽端口

編輯 `.vscode/launch.json`，在 `FastAPI 應用程式` 設定中修改 `--port` 參數：

```json
"args": [
    "main:app",
    "--reload",
    "--host",
    "127.0.0.1",
    "--port",
    "9000"  // 改為 9000
]
```

### 調整代碼格式化規則

編輯 `.vscode/settings.json`：

```json
"python.formatting.blackArgs": [
    "--line-length=120"  // 改為 120 字符
]
```

### 啟用或禁用調試日誌

編輯 `.vscode/launch.json` 中的任何配置，添加或移除：

```json
"logFile": "${workspaceFolder}/.vscode/logs/debug.log"
```

## 環境變數

若需設定環境變數，編輯 `.vscode/launch.json` 的 `env` 區塊：

```json
"env": {
    "PYTHONUNBUFFERED": "1",
    "DEBUG": "true",
    "DATABASE_URL": "postgresql://user:password@localhost/db"
}
```

## 常見問題

**Q: 為什麼調試時程式執行似乎很慢？**

A: 調試器會對性能產生一定影響。若需測試性能，可以選擇 **FastAPI 應用程式（生產模式）** 或直接從終端運行。

**Q: 如何停止執行中的調試？**

A: 按 **Shift+F5** 或點擊調試工具欄的停止按鈕。

**Q: 我的斷點沒有被觸發？**

A: 確認：
1. 斷點所在程式碼確實被執行
2. 沒有設定過濾條件導致斷點被跳過
3. `justMyCode` 設定沒有排除該文件

**Q: 如何調試特定的測試函數？**

A: 編輯 `.vscode/launch.json` 的 Pytest 配置，修改 `args`：

```json
"args": [
    "tests/test_main.py::TestRoot::test_root_endpoint",
    "-v"
]
```

## 相關文件

- [README.md](../README.md) - 專案概述
- [installation.md](installation.md) - 安裝指南
- [pytest.ini](../pytest.ini) - Pytest 配置
