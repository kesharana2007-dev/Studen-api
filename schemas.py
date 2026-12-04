from pydantic import BaseModel, EmailStr, ConfigDict


class StudentCreate(BaseModel):
    name: str
    roll_no: str
    branch: str
    email: EmailStr


class StudentResponse(BaseModel):
    id: int
    name: str
    roll_no: str
    branch: str
    email: EmailStr

    model_config = ConfigDict(from_attributes=True)