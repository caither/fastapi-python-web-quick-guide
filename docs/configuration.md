# 設定指南

本文件說明 FastAPI1 的設定選項與環境變數。

## 環境變數

在專案根目錄建立 `.env` 檔案以配置應用程式：

```env
# 應用程式設定
APP_NAME=FastAPI1
APP_VERSION=0.1.0
APP_DESCRIPTION=A FastAPI-based web application

# 伺服器設定
HOST=127.0.0.1
PORT=8000
DEBUG=True

# 資料庫設定
# DATABASE_URL=sqlite:///./test.db

# 日誌設定
LOG_LEVEL=INFO
```

## 環境變數說明

| 環境變數 | 描述 | 預設值 | 範例 |
|---------|------|--------|------|
| `APP_NAME` | 應用程式名稱 | FastAPI1 | 自訂應用名稱 |
| `APP_VERSION` | 應用程式版本 | 0.1.0 | 1.0.0 |
| `APP_DESCRIPTION` | 應用程式描述 | 應用說明 | 簡短描述 |
| `HOST` | 伺服器綁定位址 | 127.0.0.1 | 0.0.0.0 |
| `PORT` | 伺服器監聽埠號 | 8000 | 8080 |
| `DEBUG` | 偵錯模式 | False | True/False |
| `LOG_LEVEL` | 日誌等級 | INFO | DEBUG/INFO/WARNING/ERROR |

## 開發環境設定

開發環境建議設定：

```env
DEBUG=True
LOG_LEVEL=DEBUG
```

此設定提供詳細的日誌輸出和自動重新載入。

## 生產環境設定

生產環境建議設定：

```env
DEBUG=False
LOG_LEVEL=WARNING
HOST=0.0.0.0
PORT=8000
```

## 設定優先順序

1. 環境變數 (`.env` 檔案或系統環境)
2. 程式碼中的預設值

## 驗證設定

執行應用程式後，檢視日誌確認設定已正確載入：

```bash
python -m uvicorn main:app --reload
```

檢查輸出中的應用程式資訊以確認設定生效。

## 後續步驟

設定完成後，請參閱 [API 參考](api.md) 了解可用的端點。
