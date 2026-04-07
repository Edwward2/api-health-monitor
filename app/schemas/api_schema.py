from pydantic import BaseModel, HttpUrl


class ApiCreate(BaseModel):

    name: str
    url: HttpUrl


class ApiResponse(BaseModel):

    id: int
    name: str
    url: HttpUrl

    class Config:
        orm_mode = True