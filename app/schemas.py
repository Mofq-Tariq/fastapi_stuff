from pydantic import BaseModel, EmailStr, field_validator, Field
from datetime import datetime 
from typing import Optional, Annotated

NonNegativeInt = Annotated[int, Field(ge=0)]

class PostBase(BaseModel) :
    title  : str
    content: str
    published : bool=True

class PostCreate(PostBase) :
    pass

class UserOut(BaseModel) :
    id : int
    email : EmailStr
    created_at : datetime

    class Config:
        from_attributes = True

class Post(PostBase) :
    id : int 
    created_at : datetime 
    owner_id : int
    owner : UserOut

    class Config:
        from_attributes = True

class PostOut(BaseModel) :
    Post : Post
    votes : int

    class Config :
        from_attributes = True

class UserCreate(BaseModel):
    email: EmailStr
    password: str

class UserLogin(BaseModel) :
    email : EmailStr
    password : str

class Token(BaseModel) :
    access_token : str
    token_type : str

class Token_data(BaseModel) :
    id : Optional[str] = None

class Vote(BaseModel) :
    post_id : int
    dir : NonNegativeInt