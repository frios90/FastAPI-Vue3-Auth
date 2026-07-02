from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api import auth
from app.core.database import init_db
from app.core.config import settings

init_db()

app = FastAPI(
    title="FastAPI Vue3 Auth API",
    description="API con autenticación JWT y Refresh Token Rotation",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000"],
    allow_credentials=True,  # ✅ Importante para cookies
    allow_methods=["*"],
    allow_headers=["*"],
    expose_headers=["*"],
)

app.include_router(auth.router)

@app.get("/")
def root():
    return {"message": "FastAPI Vue3 Auth API", "version": "1.0.0", "status": "running"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}
