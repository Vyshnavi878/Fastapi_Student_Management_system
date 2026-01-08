from pydantic import BaseModel, field_validator, ConfigDict, EmailStr
from typing import Optional

class StudentBase(BaseModel):
    name: str
    age: int
    course: str
    email: EmailStr 

class StudentCreate(StudentBase):
    id: str

    @field_validator("id")
    def validate_id(cls, v: str):
        v = v.strip()
        if not v:
            raise ValueError("ID cannot be empty")
        if " " in v:
            raise ValueError("ID cannot contain spaces")
        if v.lower() == "none":
            raise ValueError("ID cannot be 'None'")
        return v

    @field_validator("name")
    def validate_name(cls, v: str):
        v = v.strip()
        if not v:
            raise ValueError("Name cannot be empty")
        if not all(c.isalpha() or c.isspace() for c in v):
            raise ValueError("Name should contain only letters and spaces")
        return v

    @field_validator("age")
    def validate_age(cls, v: int):
        if v <= 0:
            raise ValueError("Age must be a positive integer")
        return v

    @field_validator("course")
    def validate_course(cls, v: str):
        v = v.strip()
        if not v:
            raise ValueError("Course cannot be empty")
        if len(v) < 2:
            raise ValueError("Course name should be at least 2 characters")
        return v

    @field_validator("email")
    def validate_email(cls, v: str):
        return v.strip()


# ADDED: Missing response model
class StudentResponse(StudentBase):
    id: str

    model_config = ConfigDict(from_attributes=True)

class StudentUpdate(BaseModel):
    name: Optional[str] = None
    age: Optional[int] = None
    course: Optional[str] = None
    email: Optional[EmailStr] = None

    @field_validator("name")
    def validate_name(cls, v):
        if v is not None:
            v = v.strip()
            if not v or not all(c.isalpha() or c.isspace() for c in v):
                raise ValueError("Name should contain only letters and spaces")
        return v

    @field_validator("age")
    def validate_age(cls, v):
        if v is not None and v <= 0:
            raise ValueError("Age must be positive integer")
        return v

    @field_validator("course")
    def validate_course(cls, v):
        if v is not None:
            v = v.strip()
            if not v or len(v) < 2:
                raise ValueError("Course name at least 2 characters")
        return v
  
    @field_validator("email")
    def validate_email(cls, v):
        if v is not None:
            return v.strip()
        return v





#API ki data ela ravali ani define cheyadam. Validation (age int aa? email correct aa?)