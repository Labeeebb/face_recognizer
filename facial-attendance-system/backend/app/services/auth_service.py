from fastapi import HTTPException, Depends
from sqlalchemy.orm import Session
from app.models.user import User
from app.schemas.auth import UserCreate, UserOut
from app.core.security import hash_password, verify_password
from app.core.database import get_db

class AuthService:
    def __init__(self, db: Session):
        self.db = db

    def register_user(self, user_create: UserCreate) -> UserOut:
        user = User(**user_create.dict())
        user.password = hash_password(user_create.password)
        self.db.add(user)
        self.db.commit()
        self.db.refresh(user)
        return UserOut.from_orm(user)

    def authenticate_user(self, username: str, password: str) -> UserOut:
        user = self.db.query(User).filter(User.username == username).first()
        if not user or not verify_password(password, user.password):
            raise HTTPException(status_code=401, detail="Invalid credentials")
        return UserOut.from_orm(user)

def get_auth_service(db: Session = Depends(get_db)) -> AuthService:
    return AuthService(db)