from fastapi import APIRouter
from app.models.user import User

router = APIRouter()

@router.post("/users")
def create_user(user: User):
    return user
