from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from contextlib import asynccontextmanager
import uvicorn

from app.core.config import settings
from app.core.database import engine, Base
from app.api import auth, transactions, analytics, ai, ocr, budget, lend_borrow

# Create database tables
Base.metadata.create_all(bind=engine)

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    print("🚀 CashSathi API starting up...")
    yield
    # Shutdown
    print("👋 CashSathi API shutting down...")

app = FastAPI(
    title="CashSathi API",
    description="Smart Cash Management Backend",
    version="1.0.0",
    lifespan=lifespan
)

# CORS Configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include Routers
app.include_router(auth.router, prefix="/api/auth", tags=["Authentication"])
app.include_router(transactions.router, prefix="/api/transactions", tags=["Transactions"])
app.include_router(analytics.router, prefix="/api/analytics", tags=["Analytics"])
app.include_router(ai.router, prefix="/api/ai", tags=["AI Assistant"])
app.include_router(ocr.router, prefix="/api/ocr", tags=["OCR"])
app.include_router(budget.router, prefix="/api/budget", tags=["Budget"])
app.include_router(lend_borrow.router, prefix="/api/lend-borrow", tags=["Lend & Borrow"])

@app.get("/")
async def root():
    return {
        "message": "Welcome to CashSathi API",
        "version": "1.0.0",
        "status": "operational"
    }

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
