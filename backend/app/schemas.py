from pydantic import BaseModel, EmailStr, Field
from datetime import datetime
from typing import Literal

class UserCreate(BaseModel):
    email: EmailStr
    username: str
    password: str = Field(min_length=5, max_length=64)
    full_name: str
    
    class Config:
        from_attributes = True
    
class UserResponse(BaseModel):
    id: int
    email: str
    username: str
    is_active: bool
    full_name: str
    created_at: datetime
    
    class Config:
        from_attributes = True
        
class Token(BaseModel):
    access_token: str
    token_type: str
    
    class Config:
        from_attributes = True
    
class TaskCreate(BaseModel):
    title: str
    description: str = None
    due_date: datetime = None
    status: Literal["pending", "in_progress", "completed"] = "pending"
    priority: Literal["low", "medium", "high"] = "medium"
    category: str = None

     
class TaskResponse(BaseModel):
    id: int
    title: str
    description: str = None
    is_completed: bool
    status: Literal["pending", "in_progress", "completed"] | None = None
    due_date: datetime = None
    owner_id: int
    created_at: datetime
    priority: Literal["low", "medium", "high"] = "medium"
    category: str = None
    updated_at: datetime
    is_deleted: bool

    class Config:
        from_attributes = True
        
class TaskUpdate(BaseModel):
    title: str | None = None
    description: str | None = None
    is_completed: bool | None = None
    status: Literal["pending", "in_progress", "completed"] | None = None
    due_date: datetime | None = None
    priority: Literal["low", "medium", "high"] | None = None
    category: str | None = None
    
    class Config:
        from_attributes = True
        
class AdminStats(BaseModel):
    total_users: int
    total_tasks: int
    completed_tasks: int
    pending_tasks: int
    deleted_tasks: int


class UserTaskStats(BaseModel):
    username: str
    email: str
    total_tasks: int
    completed_tasks: int
    pending_tasks: int