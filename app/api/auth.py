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


@router.post("/login",response_model=Token)
def login(user_login:UserLogin, db:Session=Depends(get_db)):
    user = authenticate_user(db,email=user_login.email,password=user_login.password)

    access_token=create_access_token(data={"sub":str(user.id)})
    return {"access_token":access_token, "token_type":"bearer"}
