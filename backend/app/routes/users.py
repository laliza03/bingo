from fastapi import APIRouter, HTTPException, Depends
from sqlmodel import Session, select
from app.models.user import User
from app.db.connection import engine

router = APIRouter()

def get_session():
    with Session(engine) as session:
        yield session

@router.post("/users", response_model=User)
def create_user(user: User, session: Session = Depends(get_session)):
    # Check if email already exists
    existing = session.exec(
        select(User).where(User.email == user.email)
    ).first()

    if existing:
        raise HTTPException(status_code=400, detail="Email already registered")

    # Add to database
    session.add(user)
    session.commit()
    session.refresh(user)

    return user

@router.get("/users", response_model=list[User])
def list_users(session: Session = Depends(get_session)):
    users = session.exec(select(User)).all()
    return users
