# VS Code Debug 快速開始指南

## 一鍵啟動 FastAPI 調試

1. **按 F5** 或選擇 Run > Start Debugging
2. 選擇 **FastAPI 應用程式** 配置
3. 應用程式將在 http://127.0.0.1:8000 啟動

## 設置斷點

1. 點擊程式碼行號左側（灰色區域）
2. 會出現紅色斷點圖標
3. 程式執行到該行時將暫停

## 設置條件斷點

1. 右鍵點擊斷點
2. 選擇 "Edit Breakpoint"
3. 輸入條件表達式（例如：`id > 5`）

## 調試工具欄

程式暫停時，頂部會出現工具欄：

- ⏯️ 繼續執行
- ⏭️ 逐步執行（Step Over）
- ⬇️ 進入函數（Step Into）
- ⬆️ 跳出函數（Step Out）
- 🔄 重新啟動
- ⏹️ 停止

## 查看變數值

1. 在 **Variables** 面板檢查當前作用域的變數
2. 在 **Watch** 面板添加監視表達式
3. 在 **Debug Console** 執行任意 Python 代碼

## 可用的執行配置

從工具欄的下拉菜單選擇：

- **FastAPI 應用程式** - 開發模式（F5）
- **FastAPI 應用程式（生產模式）** - 測試生產環境
- **Pytest 測試** - 執行單位測試
- **Pytest 測試（涵蓋率報告）** - 生成覆蓋率報告

## 使用 Tasks 執行常見命令

按 `Ctrl+Shift+P`，輸入 "Run Task"：

- `FastAPI: 開發模式` - 後台啟動服務器
- `Pytest: 執行所有測試` - 運行測試
- `Pytest: 測試涵蓋率` - 生成 HTML 報告
- `格式化: Black` - 自動格式化代碼
- `Linting: Ruff` - 檢查代碼質量

## 常見快鍵

| 快捷鍵 | 功能 |
|--------|------|
| F5 | 啟動/繼續調試 |
| Shift+F5 | 停止調試 |
| F9 | 設置/移除斷點 |
| F10 | 逐步執行 |
| F11 | 進入函數 |
| Shift+F11 | 跳出函數 |
| Ctrl+Shift+D | 打開 Run and Debug 檢視 |
| Ctrl+Shift+P | 打開命令選單 |

## 更多資訊

詳見 [docs/vscode-setup.md](../docs/vscode-setup.md)
