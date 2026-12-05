from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field

class ProjectCreate(BaseModel):
    name: str = Field(min_length=1, max_length=200)
    description: str | None = None

class ProjectUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=1, max_length=200)
    description: str | None = None

class ProjectRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    description: str | None
    created_at: datetime

class TaskCreate(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    description: str | None = None
    status: str = Field(min_length=1, max_length=32)
    priority: str = Field(min_length=1, max_length=16)
    project_id: int
    asignee_id: int
    label_id: int
    
class TaskUpdate(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    description: str | None = None
    status: str = Field(min_length=1, max_length=32)
    priority: str = Field(min_length=1, max_length=16)
    project_id: int
    asignee_id: int
    label_id: int

class TaskRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    status: str
    priority: str
    description: str | None
    created_at: datetime
    updated_at: datetime
    project_id: int
    asignee_id: int
    label_id: int

class LabelCreate(BaseModel):
    name: str = Field(min_length=1, max_length=64)
    color: str = Field(min_length=1, max_length=7)

class LabelUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=1, max_length=64)
    color: str = Field(min_length=1, max_length=7)

class LabelRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    color: str
    created_at: datetime

class UserCreate(BaseModel):
    email: str = Field(min_length=1, max_length=255)
    display_name: str = Field(min_length=1, max_length=255)
    role: str = Field(min_length=1, max_length=255)

class UserUpdate(BaseModel):
    email: str = Field(min_length=1, max_length=255)
    display_name: str = Field(min_length=1, max_length=255)
    role: str = Field(min_length=1, max_length=255)

class UserRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    email: str
    display_name: str
    role: str
    created_at: datetime

class CommentCreate(BaseModel):
    name: str = Field(min_length=1, max_length=200)
    description: str | None = None
    task_id: int
    author_id : int

class CommentUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=1, max_length=200)
    description: str | None = None
    task_id: int
    author_id : int

class CommentRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    description: str | None
    created_at: datetime
    task_id: int
    author_id : int