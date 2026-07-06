from pydantic import BaseModel, EmailStr


class StudentCreate(BaseModel):
    full_name: str
    email: EmailStr
    grade_level: str


class StudentResponse(BaseModel):
    id: int
    full_name: str
    email: str
    grade_level: str

    model_config = {"from_attributes": True}