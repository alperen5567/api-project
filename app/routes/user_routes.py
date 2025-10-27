from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from .. import crud, auth, schemas
from ..database import get_db
from ..models import User

router = APIRouter(
    prefix="/users",
    tags=["users"]
)


@router.post("/register", response_model=schemas.UserResponse, status_code=201)
def register_user(
    user_data: schemas.UserCreate,
    db: Session = Depends(get_db)
):
    """
    Yeni kullanıcı oluşturur.
    - Şifre hashlenir
    - username/email benzersiz olmalı
    Geriye UserResponse döner (şifreyi asla döndürmeyiz).
    """
    new_user: User = crud.create_user(db, user_data)
    return new_user


@router.post("/login")
def login_user(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):
    """
    OAuth2PasswordRequestForm beklenen alanlar:
    - username
    - password

    Biz username alanına hem username hem email kabul ediyoruz ki
    kullanıcı ister e-posta ister kullanıcı adıyla login olabilsin.
    """

    # 1. Kullanıcıyı bul
    user = crud.get_user_by_email(db, form_data.username)
    if user is None:
        user = crud.get_user_by_username(db, form_data.username)

    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Kullanıcı bulunamadı."
        )

    # 2. Şifre kontrol
    if not auth.verify_password(form_data.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Şifre hatalı."
        )

    # 3. Token üret
    access_token = auth.create_access_token(
        data={"sub": user.email}  # sub claim = email
    )

    # 4. Token döndür
    return {
        "access_token": access_token,
        "token_type": "bearer"
    }
