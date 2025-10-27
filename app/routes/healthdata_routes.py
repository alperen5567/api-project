from typing import List
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from .. import auth, crud, schemas
from ..database import get_db
from ..models import User

router = APIRouter(
    prefix="/healthdata",
    tags=["healthdata"]
)


@router.post("/", response_model=schemas.HealthDataResponse)
def create_health_data(
    data: schemas.HealthDataCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(auth.get_current_user)
):
    """
    Kullanıcının kendi health data kaydını oluşturur.
    Authorization: Bearer <token> zorunlu.
    """
    return crud.create_health_data(
        db=db,
        owner_id=current_user.id,
        data=data
    )


@router.get("/", response_model=List[schemas.HealthDataResponse])
def list_my_health_data(
    db: Session = Depends(get_db),
    current_user: User = Depends(auth.get_current_user)
):
    """
    Giriş yapan kullanıcının TÜM health data geçmişini döndürür.
    """
    return crud.list_health_data_for_user(
        db=db,
        owner_id=current_user.id
    )


@router.put("/{record_id}", response_model=schemas.HealthDataResponse)
def update_my_health_data(
    record_id: int,
    data: schemas.HealthDataCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(auth.get_current_user)
):
    """
    Belirli bir health data kaydını günceller.
    Sadece kendi kaydını güncelleyebilirsin.
    """
    return crud.update_health_data(
        db=db,
        record_id=record_id,
        owner_id=current_user.id,
        data=data
    )


@router.delete("/{record_id}")
def delete_my_health_data(
    record_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(auth.get_current_user)
):
    """
    Belirli bir health data kaydını siler.
    Sadece kendi kaydını silebilirsin.
    """
    return crud.delete_health_data(
        db=db,
        record_id=record_id,
        owner_id=current_user.id
    )
