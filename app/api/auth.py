from fastapi import APIRouter,Depends,HTTPException,status
from sqlalchemy.orm import Session


from app.schemas.user import UserCreate,UserLogin,Token
from app.crud.user import create_user, authenticate_user
from app.core.database import get_db
from app.core.security import create_access_token

router = APIRouter(prefix="/auth",tags=["Auth"])

@router.post("/create_user")
def register(user:UserCreate, db:Session=Depends(get_db)):
    return create_user(db,user.email,user.password,user.role)
