import os
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from app.queries import get_all_projects_and_developers, get_skill_gap

app = FastAPI(title="Skill Knowledge Graph API")

# Define allowed origins
# Includes local Vite development and deployed frontend URLs
origins = [
    "http://localhost:5173",                     # Local Vite dev server
    "http://localhost:3000",                     # Local React dev server
    os.getenv("FRONTEND_URL", ""),              # Dynamic URL from Render Environment Variables
]

# Clean out empty strings if FRONTEND_URL is not set locally
allowed_origins = [origin for origin in origins if origin]

app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins if allowed_origins else ["*"], # Fallback during testing
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def health_check():
    """Simple root check to verify the server is live."""
    return {"status": "ok", "message": "Skill Knowledge Graph API is running"}

@app.get("/api/initial-data")
def read_initial_data():
    try:
        return get_all_projects_and_developers()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/skill-gap")
def read_skill_gap(dev_id: str, project_id: str):
    try:
        return get_skill_gap(dev_id, project_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))