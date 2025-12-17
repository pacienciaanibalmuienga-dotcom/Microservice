from fastapi import FastAPI,Depends
from sqlalchemy.orm import Session
from database import Base,engine,SessionLocal
from models import Curso
from schemas import CursoCreate,CursoResponse
from typing import List

Base.metadata.create_all(bind=engine)
app=FastAPI(title="Microserviço de Curso")

def get_db():
    db=SessionLocal()
    try: yield db
    finally: db.close()

@app.get("/health")
def health(): return {"status":"UP"}

@app.post("/cursos",response_model=CursoResponse)
def create(item:CursoCreate,db:Session=Depends(get_db)):
    obj=Curso(**item.dict())
    db.add(obj); db.commit(); db.refresh(obj); return obj

@app.get("/cursos",response_model=List[CursoResponse])
def list_all(db:Session=Depends(get_db)):
    return db.query(Curso).all()
