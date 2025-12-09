"""FastAPI application instance."""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from api.endpoints import users, requests
from config.settings import settings

# Create FastAPI app
app = FastAPI(
    title="Telegram Service Bot API",
    description="REST API for accessing bot database",
    version="1.0.0"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify allowed origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(users.router, prefix="/api")
app.include_router(requests.router, prefix="/api")


@app.get("/")
async def root():
    """Root endpoint."""
    return {
        "message": "Telegram Service Bot API",
        "version": "1.0.0",
        "docs": "/docs"
    }


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy"}

