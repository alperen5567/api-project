from sqlalchemy.orm import Session
from . import models, schemas
from .auth import get_password_hash
from fastapi import HTTPException, status


# =========================
# USER CRUD
# =========================

def get_user_by_email(db: Session, email: str):
    return db.query(models.User).filter(models.User.email == email).first()


def get_user_by_username(db: Session, username: str):
    return db.query(models.User).filter(models.User.username == username).first()


def create_user(db: Session, user_data: schemas.UserCreate):
    """
    Yeni kullanıcı oluştur.
    - username ve email unique olmalı
    - password hashlenerek saklanmalı
    """
    # email zaten var mı kontrol
    if get_user_by_email(db, user_data.email):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Bu e-posta zaten kayıtlı."
        )

    # username zaten var mı kontrol
    if get_user_by_username(db, user_data.username):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Bu kullanıcı adı zaten kullanılıyor."
        )

    db_user = models.User(
        username=user_data.username,
        email=user_data.email,
        hashed_password=get_password_hash(user_data.password),
    )

    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user


# =========================
# HEALTH DATA CRUD
# =========================

def create_health_data(
    db: Session,
    owner_id: int,
    data: schemas.HealthDataCreate
):
    record = models.HealthData(
        weight=data.weight,
        heart_rate=data.heart_rate,
        sleep_hours=data.sleep_hours,
        steps=data.steps,
        owner_id=owner_id,
    )
    db.add(record)
    db.commit()
    db.refresh(record)
    return record


def list_health_data_for_user(db: Session, owner_id: int):
    return (
        db.query(models.HealthData)
        .filter(models.HealthData.owner_id == owner_id)
        .order_by(models.HealthData.date.desc())
        .all()
    )


def get_health_data_by_id(db: Session, record_id: int, owner_id: int):
    return (
        db.query(models.HealthData)
        .filter(
            models.HealthData.id == record_id,
            models.HealthData.owner_id == owner_id
        )
        .first()
    )


def update_health_data(
    db: Session,
    record_id: int,
    owner_id: int,
    data: schemas.HealthDataCreate
):
    record = get_health_data_by_id(db, record_id, owner_id)
    if record is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Kayıt bulunamadı veya bu kayda erişim iznin yok."
        )

    record.weight = data.weight
    record.heart_rate = data.heart_rate
    record.sleep_hours = data.sleep_hours
    record.steps = data.steps

    db.commit()
    db.refresh(record)
    return record


def delete_health_data(db: Session, record_id: int, owner_id: int):
    record = get_health_data_by_id(db, record_id, owner_id)
    if record is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Kayıt bulunamadı veya bu kayda erişim iznin yok."
        )

    db.delete(record)
    db.commit()
    return {"detail": "Silindi"}
