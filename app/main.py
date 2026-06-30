from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from app.routers import users
from app.database import engine, Base
import logging

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Create database tables
Base.metadata.create_all(bind=engine)

# Initialize FastAPI app
app = FastAPI(
    title="FastAPI CRUD API",
    description="A complete CRUD API built with FastAPI",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # For development only - restrict in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(users.router)

# Root endpoint
@app.get(
    "/",
    summary="API Root",
    description="Welcome to the FastAPI CRUD API"
)
async def root():
    return {
        "message": "Welcome to FastAPI CRUD API",
        "version": "1.0.0",
        "endpoints": {
            "POST /api/users": "Create a new user",
            "GET /api/users": "Get all users",
            "GET /api/users/{id}": "Get user by ID",
            "GET /api/users/search?q=": "Search users",
            "PUT /api/users/{id}": "Update user",
            "DELETE /api/users/{id}": "Delete user"
        },
        "documentation": {
            "Swagger UI": "/docs",
            "ReDoc": "/redoc",
            "OpenAPI JSON": "/openapi.json"
        }
    }

# Health check endpoint
@app.get(
    "/health",
    summary="Health Check",
    description="Check if the API is running"
)
async def health_check():
    return {
        "status": "healthy",
        "message": "API is running smoothly"
    }

# Exception handler
@app.exception_handler(HTTPException)
async def http_exception_handler(request, exc):
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "detail": exc.detail,
            "status_code": exc.status_code
        }
    )

# Global exception handler
@app.exception_handler(Exception)
async def global_exception_handler(request, exc):
    logger.error(f"Unhandled exception: {exc}")
    return JSONResponse(
        status_code=500,
        content={
            "detail": "An internal server error occurred",
            "status_code": 500
        }
    )

# Run the app
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )