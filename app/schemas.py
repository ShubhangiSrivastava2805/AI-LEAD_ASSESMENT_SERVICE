from pydantic import BaseModel


class UserCreate(BaseModel):
    name: str
    email: str


class UserResponse(BaseModel):
    id: int
    name: str
    email: str

    class Config:
        from_attributes = True


class LeadCreate(BaseModel):
    name: str
    age: int
    occupation: str
    monthly_income: int


class LeadResponse(BaseModel):
    id: int
    name: str
    age: int
    occupation: str
    monthly_income: int

    class Config:
        from_attributes = True