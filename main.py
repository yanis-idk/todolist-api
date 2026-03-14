import schemas,models,security,jwt_auth,database
from fastapi.security import OAuth2PasswordBearer
from fastapi import FastAPI,Depends,HTTPException
from typing import Annotated
from sqlalchemy.orm import Session
app = FastAPI()
models.base.metadata.create_all(bind=database.engine)
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/login")

def get_token(token : Annotated[str,Depends(oauth2_scheme)]):
    payload = jwt_auth.verifytokken(token)
    if payload==None:
        raise HTTPException(status_code=405,detail="invalid token")
    return payload

def get_db():

    db = database.localsession()
    try:
        yield db
    finally:
        db.close()

operation = Annotated[Session,Depends(get_db)]

@app.post("/register",response_model=schemas.Userresponse,status_code=201)
def register(db : operation,users:schemas.Usercreate):
    user = db.query(models.User).filter(models.User.email==users.email).first()
    if  user:
        raise HTTPException(status_code=405,detail="user already exist")
    hashed_password = security.hashed_pass(users.password)
    user = models.User(email=users.email,password=hashed_password)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user
@app.post("/login",response_model=schemas.Token,status_code=201)
def login(db : operation,users:schemas.Usercreate):
    user = db.query(models.User).filter(models.User.email==users.email).first()
    if not user:
        raise HTTPException(status_code=404,detail="user not found")
    password = security.verify_hash(users.password,user.password)
    if not password:
        raise HTTPException(status_code=404,detail="user not found")
    token = jwt_auth.createtokken({"id": user.id, "email": user.email})
    return {"tokken_access": token,"token_type" :  "bearer"}
@app.post("/main",response_model=schemas.Taskresponse)
def add(validatetoken : Annotated[dict, Depends(get_token)],db:operation,tasks:schemas.Taskcreate):
    task = models.tasks(task=tasks.task,user_id=validatetoken["id"])
    db.add(task)
    db.commit()
    db.refresh(task)
    return task
@app.put("/main/update",response_model=schemas.Taskresponse)
def update(id:int,validatetoken : Annotated[dict, Depends(get_token)],db:operation,tasks:schemas.Taskcreate):
    exist = db.query(models.tasks).filter(models.tasks.id == id,models.tasks.user_id == validatetoken["id"]).first()
    if not exist:
        raise HTTPException(status_code=404, detail="task not found")
    exist.task = tasks.task
    
    db.commit()
    db.refresh(exist)
    return exist
@app.delete("/main/delete",response_model=schemas.Taskresponse)
def delete(id:int,validatetoken : Annotated[dict, Depends(get_token)],db:operation,tasks:schemas.Taskcreate):
    exist = db.query(models.tasks).filter(models.tasks.id==tasks.task.id,models.tasks.user_id == validatetoken["id"]).first()
    if not exist:
        raise HTTPException(status_code=404,detail="task not found")
    db.delete(exist)
    db.commit()

@app.get("/main",response_model=list[schemas.Taskresponse])
def show(validatetoken : Annotated[dict, Depends(get_token)],db:operation):
    return db.query(models.tasks).filter(models.tasks.user_id == validatetoken["id"]).all()








