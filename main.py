from fastapi import FastAPI
import uvicorn
from config import dotenv

dotenv()

from routers.analytics import router as analytics_router



app = FastAPI(title="GA4 Analytics Dashboard API")

app.include_router(analytics_router)

if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="127.0.0.1",
        port=8000,
        reload=True
    )
