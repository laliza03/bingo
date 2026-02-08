
from fastapi import FastAPI
from sqlmodel import Session, text
from app.db.connection import engine

app = FastAPI()


@app.get("/")
def test_database():
    with Session(engine) as session:
        result = session.exec(text("SELECT 1")).first()
        return {"database_connection": result}
