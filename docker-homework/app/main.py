import uvicorn
from fastapi import Depends, FastAPI
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session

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

@app.post('/projects/', response_model = schemas.ProjectRead, status_code=status.HTTP_201_CREATED)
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

@app.post('/tasks/', response_model = schemas.TaskRead, status_code=status.HTTP_201_CREATED)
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

@app.post('/users/', response_model = schemas.UserRead, status_code=status.HTTP_201_CREATED)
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

@app.post('/labels/', response_model = schemas.LabelRead, status_code=status.HTTP_201_CREATED)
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

@app.post('/comments/', response_model = schemas.CommentRead, status_code=status.HTTP_201_CREATED)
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

import unittest
from fastapi.testclient import TestClient

# testing ig; no "textbook" material 
# so i looked up existing solutions on stackoverflow (and others) but it might be bad or really wrong
class tests():
    def setUp(self) -> None:
        self.client = TestClient(app)

     def test_home_page(self):
        response = self.client.get("/")
        assert response.status_code == 200

    # from sqlmodel dot tiangolo dot com guides about testing applications with fastapi and sqlmodel
    def get_session_override():  
        return session  
        
    def test_projects(self):
        app.dependency_overrides[get_session] = get_session_override  

        response = self.client.get("/projects/")
        assert response.status_code == 200

        response = client.post(
            "/projects/", json={"name": "Project1", "description": "test project1"}
        )
        app.dependency_overrides.clear()  
        data = response.json()

        assert response.status_code == 201
        assert data["name"] == "Project1"
        assert data["description"] == "test project1"
        assert data["id"] is not None
        assert data["created_at"] is not None

    def test_tasks(self):
        app.dependency_overrides[get_session] = get_session_override  

        response = self.client.get("/tasks/")
        assert response.status_code == 200

        response = client.post(
            "/tasks/", json={"title": "Task1", "description": "test task1", /
            "status":"test", "priority":"test1", "project_id":"1", "asignee_id":"1", "label_id":"1"}
        )
        app.dependency_overrides.clear()  
        data = response.json()

        assert response.status_code == 201
        assert data["title"] == "Test1"
        assert data["description"] == "test task1"
        assert data["status"] == "test"
        assert data["priority"] == "test1"
        assert data["id"] is not None
        assert data["project_id"] is not None
        assert data["asignee_id"] is not None
        assert data["label_id"] is not None
        assert data["created_at"] is not None
        assert data["updated_at"] is not None

    def test_users(self):
        app.dependency_overrides[get_session] = get_session_override  

        response = self.client.get("/users/")
        assert response.status_code == 200

        response = client.post(
            "/users/", json={"display_name": "User1", "email": "mail@", "role":"student"}
        )
        app.dependency_overrides.clear()  
        data = response.json()

        assert response.status_code == 201
        assert data["display_name"] == "User1"
        assert data["email"] == "mail@"
        assert data["role"] == "student"
        assert data["id"] is not None
        assert data["created_at"] is not None

    def test_labels(self):
        app.dependency_overrides[get_session] = get_session_override  

        response = self.client.get("/labels/")
        assert response.status_code == 200

        response = client.post(
            "/labels/", json={"name": "Blue", "color": "#000000"}
        )
        app.dependency_overrides.clear()  
        data = response.json()

        assert response.status_code == 201
        assert data["name"] == "Blue"
        assert data["color"] == "#000000"
        assert data["id"] is not None
        assert data["created_at"] is not None

    def test_comments(self):
        app.dependency_overrides[get_session] = get_session_override  

        response = self.client.get("/comments/")
        assert response.status_code == 200

        response = client.post(
            "/comments/", json={"name": "Comment1", "description": "lets see if it works", /
            "task_id": "1", "author_id":"1"}
        )
        app.dependency_overrides.clear()  
        data = response.json()

        assert response.status_code == 201
        assert data["name"] == "Comment1"
        assert data["description"] == "lets see if it works"
        assert data["id"] is not None
        assert data["created_at"] is not None
        assert data["author_id"] is not None
        assert data["task_id"] is not None


if __name__ == '__main__':
    uvicorn.run('main:app', host="0.0.0.0")

