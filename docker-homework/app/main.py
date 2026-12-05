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
def get_db() -> Generator[Session, None, None]:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
        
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

#tasks
@app.get('/tasks/', response_model=list[schemas.TaskRead])
def list_tasks(db: Session = Depends(get_db)):
    return db.scalars(select(models.Task).order_by(models.Task.id)).all()
    
@app.get('/tasks/{task_id}', response_model = schemas.TaskRead)
def get_task(
    task_id: int,
    db: Session = Depends(get_db)
): 
    task = db.get(models.Task, task_id)
    return task

@app.post('/tasks/', response_model = schemas.TaskRead)
def create_task(
    payload: schemas.TaskCreate,
    db: Session = Depends(get_db)
): 
    task = models.Task(**payload.model_dump())
    db.add(task)
    db.commit()
    db.refresh(task)
    return task

@app.patch('/tasks/{task_id}', response_model = schemas.TaskRead)
def update_task(
    task_id: int,
    payload: schemas.TaskUpdate,
    db: Session = Depends(get_db)
): 
    task = db.get(models.Task, task_id)
    for field, value in payload.model_dump(exclude_unset=True).items():
        setattr(task, field, value)
    db.commit()
    db.refresh(task)
    return task

@app.delete('/tasks/{task_id}')
def delete_task(
    task_id: int,
    db: Session = Depends(get_db)
) -> None:
    task = db.get(models.Task, task_id)
    db.delete(task)
    db.commit()

#users
@app.get('/users/', response_model=list[schemas.UsersRead])
def list_users(db: Session = Depends(get_db)):
    return db.scalars(select(models.Users).order_by(models.Users.id)).all()
    
@app.get('/users/{user_id}', response_model = schemas.UserRead)
def get_user(
    user_id: int,
    db: Session = Depends(get_db)
): 
    user = db.get(models.User, user_id)
    return user

@app.post('/users/', response_model = schemas.UserRead)
def create_user(
    payload: schemas.UserCreate,
    db: Session = Depends(get_db)
): 
    user = models.User(**payload.model_dump())
    db.add(user)
    db.commit()
    db.refresh(user)
    return user

@app.patch('/users/{user_id}', response_model = schemas.UserRead)
def update_user(
    user_id: int,
    payload: schemas.UserUpdate,
    db: Session = Depends(get_db)
): 
    user = db.get(models.User, user_id)
    for field, value in payload.model_dump(exclude_unset=True).items():
        setattr(user, field, value)
    db.commit()
    db.refresh(user)
    return user

@app.delete('/users/{user_id}')
def delete_user(
    user_id: int,
    db: Session = Depends(get_db)
) -> None:
    user = db.get(models.User, user_id)
    db.delete(user)
    db.commit()

#labels
@app.get('/labels/', response_model=list[schemas.LabelRead])
def list_labels(db: Session = Depends(get_db)):
    return db.scalars(select(models.Label).order_by(models.Label.id)).all()
    
@app.get('/labels/{label_id}', response_model = schemas.LabelRead)
def get_label(
    label_id: int,
    db: Session = Depends(get_db)
): 
    label = db.get(models.Label, label_id)
    return label

@app.post('/labels/', response_model = schemas.LabelRead)
def create_label(
    payload: schemas.LabelCreate,
    db: Session = Depends(get_db)
): 
    label = models.Label(**payload.model_dump())
    db.add(label)
    db.commit()
    db.refresh(label)
    return label

@app.patch('/labels/{label_id}', response_model = schemas.LabelRead)
def update_label(
    label_id: int,
    payload: schemas.LabelUpdate,
    db: Session = Depends(get_db)
): 
    label = db.get(models.Label, label_id)
    for field, value in payload.model_dump(exclude_unset=True).items():
        setattr(label, field, value)
    db.commit()
    db.refresh(label)
    return label

@app.delete('/labels/{label_id}')
def delete_label(
    label_id: int,
    db: Session = Depends(get_db)
) -> None:
    label = db.get(models.Label, label_id)
    db.delete(label)
    db.commit()

#comments
@app.get('/comments/', response_model=list[schemas.CommentsRead])
def list_comments(db: Session = Depends(get_db)):
    return db.scalars(select(models.Comment).order_by(models.Comment.id)).all()
    
@app.get('/comments/{comment_id}', response_model = schemas.CommentRead)
def get_comment(
    comment_id: int,
    db: Session = Depends(get_db)
): 
    comment = db.get(models.Comment, comment_id)
    return comment

@app.post('/comments/', response_model = schemas.CommentRead)
def create_comment(
    payload: schemas.CommentCreate,
    db: Session = Depends(get_db)
): 
    comment = models.Comment(**payload.model_dump())
    db.add(comment)
    db.commit()
    db.refresh(comment)
    return comment

@app.patch('/comments/{comment_id}', response_model = schemas.CommentRead)
def update_comment(
    comment_id: int,
    payload: schemas.CommentUpdate,
    db: Session = Depends(get_db)
): 
    comment = db.get(models.Comment, comment_id)
    for field, value in payload.model_dump(exclude_unset=True).items():
        setattr(comment, field, value)
    db.commit()
    db.refresh(comment)
    return comment

@app.delete('/comments/{comment_id}')
def delete_comment(
    comment_id: int,
    db: Session = Depends(get_db)
) -> None:
    comment = db.get(models.Comment, comment_id)
    db.delete(comment)
    db.commit()

client = TestClient(app)

def test_read_main():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message" : "primvet"}

if __name__ == '__main__':
    uvicorn.run('main:app', host="0.0.0.0")

