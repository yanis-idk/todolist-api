from database import base
from sqlalchemy import Column,String,Integer


class User(base):
    __tablename__ = "users"

    id = Column(Integer,index=True,primary_key=True)
    email = Column(String,index=True,unique=True)
    password = Column(String)


class tasks(base):
    __tablename__ = "tasks"
    id = Column(Integer,index=True,primary_key=True)
    task = Column(String)
    user_id = Column(Integer)
    
    