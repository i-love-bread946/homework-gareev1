import uvicorn
from fastapi import Depends, FastAPI
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session

from fastapi.testclient import TestClient

from app import models, schemas
from app.database import get_db

from typing import Literal

#TaskStatus = Literal["open", "in_progress", "done"]
#TaskPriority = Literal["low", "medium", "high"]

app = FastAPI(title="fastAPI attempt")

@app.get('/')
def hello():
    return {"message" : "primvet"}

@app.get('/health')
def health() -> dict[str, str]:
    return {"status" : "ok"}

#projects alas i wonder if it works
@app.get('/projects/', response_model=list[schemas.ProjectRead])
def list_projects(db: Session = Depends(get_db)):
    return db.scalars(select(models.Project).order_by(models.Project.id)).all()
    
@app.get('/projects/{project_id}', response_model = schemas.ProjectRead)
def get_project(
    project_id: int,
    db: Session = Depends(get_db)
): 
    project = db.get(models.Project, project_id)
    return project

@app.post('/projects/', response_model = schemas.ProjectRead)
def create_project(
    payload: schemas.ProjectCreate,
    db: Session = Depends(get_db)
): 
    project = models.Project(**payload.model_dump())
    db.add(project)
    db.commit()
    db.refresh(project)
    return project

@app.patch('/projects/{project_id}', response_model = schemas.ProjectRead)
def update_project(
    project_id: int,
    payload: schemas.ProjectUpdate,
    db: Session = Depends(get_db)
): 
    project = db.get(models.Project, project_id)
    for field, value in payload.model_dump(exclude_unset=True).items():
        setattr(project, field, value)
    db.commit()
    db.refresh(project)
    return project

@app.delete('/projects/{project_id}')
def delete_project(
    project_id: int,
    db: Session = Depends(get_db)
) -> None:
    project = db.get(models.Project, project_id)
    db.delete(project)
    db.commit()


client = TestClient(app)

def test_read_main():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message" : "primvet"}

if __name__ == '__main__':
    uvicorn.run('main:app', host="0.0.0.0")

