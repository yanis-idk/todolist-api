from pydantic import BaseModel
from typing import Annotated


class Usercreate(BaseModel):
    email : str
    password : str

class Userresponse(BaseModel):
    id:int
    email:str


    class Config:
        from_attributes = True

class Taskcreate(BaseModel):
    task : str

class Taskresponse(BaseModel):
    id : int
    task : str

    class Config:
        from_attributes = True

class Token(BaseModel):
    tokken_access : str
    token_type :  str

