from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime


# User Schemas
class UserBase(BaseModel):
    email: EmailStr
    role: int  # 0: Student, 1: Teacher, 2: Admin


class UserCreate(UserBase):
    password: str


class UserResponse(UserBase):
    id: str
    name: Optional[str] = None
    class_name: Optional[str] = None
    is_active: bool
    created_at: datetime

    class Config:
        from_attributes = True


class UserCreateRequest(BaseModel):
    """Schema for admin creating new users"""
    email: EmailStr
    password: str
    name: str
    role: int  # 0: Student, 1: Teacher, 2: Admin
    class_name: Optional[str] = None  # Only for students


class UserCreateGoogleRequest(BaseModel):
    """Schema for admin adding Google OAuth users"""
    email: EmailStr
    name: str
    role: int  # 0: Student, 1: Teacher, 2: Admin
    class_name: Optional[str] = None  # Only for students


class UserUpdateRequest(BaseModel):
    """Schema for admin updating user information"""
    name: Optional[str] = None
    role: Optional[int] = None
    class_name: Optional[str] = None
    is_active: Optional[bool] = None


# Login Schemas
class LoginRequest(BaseModel):
    email: EmailStr
    password: str


class LoginResponse(BaseModel):
    access_token: str
    token_type: str
    user: UserResponse


# Google OAuth Schemas
class GoogleLoginRequest(BaseModel):
    credential: str  # Google ID token


class GoogleCallbackRequest(BaseModel):
    code: str


# Token Schemas
class Token(BaseModel):
    access_token: str
    token_type: str


class TokenData(BaseModel):
    user_id: Optional[str] = None
    email: Optional[str] = None
    role: Optional[int] = None


# Audit Log Schemas
class AuditLogCreate(BaseModel):
    user_id: str
    action: str
    ip_address: Optional[str] = None


class AuditLogResponse(BaseModel):
    id: int
    user_id: str
    action: str
    ip_address: Optional[str]
    timestamp: datetime

    class Config:
        from_attributes = True
