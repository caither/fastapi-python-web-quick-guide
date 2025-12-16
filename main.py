"""
FastAPI1 主應用程式
"""

from fastapi import FastAPI
from fastapi.responses import JSONResponse

app = FastAPI(
    title="FastAPI1",
    description="A FastAPI-based web application",
    version="0.1.0",
)


@app.get("/")
async def root():
    """根路徑端點，傳回歡迎訊息"""
    return {
        "message": "Welcome to FastAPI1",
        "version": "0.1.0",
    }


@app.get("/health")
async def health_check():
    """健康檢查端點"""
    return JSONResponse(
        status_code=200,
        content={"status": "healthy"},
    )


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "main:app",
        host="127.0.0.1",
        port=8000,
        reload=True,
    )
