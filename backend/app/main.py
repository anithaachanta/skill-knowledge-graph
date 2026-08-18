import os
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from backend.app.queries import get_all_projects_and_developers, get_skill_gap

app = FastAPI(title="Skill Knowledge Graph API")

# Define allowed origins
origins = [
    "http://localhost:5173",                     # Local Vite dev server
    "http://localhost:3000",                     # Local React dev server
    os.getenv("FRONTEND_URL", ""),              # Dynamic frontend URL from Render environment variables
]

# Filter out empty string if FRONTEND_URL is not set yet
allowed_origins = [origin for origin in origins if origin]

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"] if not os.getenv("FRONTEND_URL") else allowed_origins,  # Fallback to "*" during early testing
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def health_check():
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