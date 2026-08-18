from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from app.queries import get_all_projects_and_developers, get_skill_gap

app = FastAPI(title="Skill Knowledge Graph API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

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