from datetime import datetime
from typing import List
from pydantic import BaseModel, Field, EmailStr


# =========================
# HEALTH DATA SCHEMAS
# =========================

class HealthDataBase(BaseModel):
    weight: float = Field(..., gt=0, lt=500, description="Weight in kg")
    heart_rate: int = Field(..., ge=30, le=220, description="BPM")
    sleep_hours: float = Field(..., ge=0, le=24, description="Sleep duration (hours)")
    steps: int = Field(..., ge=0, le=200000, description="Daily steps count")


class HealthDataCreate(HealthDataBase):
    pass


class HealthDataResponse(HealthDataBase):
    id: int
    date: datetime
    owner_id: int

    class Config:
        orm_mode = True


# =========================
# USER SCHEMAS
# =========================

class UserBase(BaseModel):
    username: str = Field(..., min_length=3, max_length=50)
    email: EmailStr


class UserCreate(UserBase):
    password: str = Field(..., min_length=6, max_length=128)


class UserResponse(UserBase):
    id: int
    health_data: List[HealthDataResponse] = Field(default_factory=list)

    class Config:
        orm_mode = True
