from fastapi import FastAPI,Depends
from sqlalchemy.orm import Session
from database import Base,engine,SessionLocal
from models import Aluno
from schemas import AlunoCreate,AlunoResponse
from typing import List

Base.metadata.create_all(bind=engine)
app=FastAPI(title="Microserviço de Aluno")

def get_db():
    db=SessionLocal()
    try: yield db
    finally: db.close()

@app.get("/health")
def health(): return {"status":"UP"}

@app.post("/alunos",response_model=AlunoResponse)
def create(item:AlunoCreate,db:Session=Depends(get_db)):
    obj=Aluno(**item.dict())
    db.add(obj); db.commit(); db.refresh(obj); return obj

@app.get("/alunos",response_model=List[AlunoResponse])
def list_all(db:Session=Depends(get_db)):
    return db.query(Aluno).all()
