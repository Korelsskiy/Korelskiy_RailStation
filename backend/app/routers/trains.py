from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy import or_, select
from sqlalchemy.orm import Session

from ..database import get_db
from ..models import TrainCard
from ..schemas import TrainCardCreate, TrainCardRead, TrainCardUpdate

router = APIRouter(prefix="/api/trains", tags=["Train cards"])


@router.get("", response_model=list[TrainCardRead])
def list_train_cards(
    search: str | None = Query(None, description="Поиск по конечным пунктам, начальным пунктам, номеру или названию поезда"),
    direction: str | None = Query(None, description="arrival или departure"),
    status_value: str | None = Query(None, alias="status", description="Статус карточки"),
    db: Session = Depends(get_db),
):
    query = select(TrainCard)

    if search:
        pattern = f"%{search}%"
        query = query.where(
            or_(
                TrainCard.destination_station.ilike(pattern),
                TrainCard.origin_station.ilike(pattern),
                TrainCard.train_number.ilike(pattern),
                TrainCard.train_name.ilike(pattern),
            )
        )

    if direction:
        query = query.where(TrainCard.direction == direction)

    if status_value:
        query = query.where(TrainCard.status == status_value)

    query = query.order_by(TrainCard.scheduled_time.asc())
    return db.execute(query).scalars().all()


@router.get("/{train_id}", response_model=TrainCardRead)
def get_train_card(train_id: int, db: Session = Depends(get_db)):
    card = db.get(TrainCard, train_id)
    if card is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Карточка поезда не найдена")
    return card


@router.post("", response_model=TrainCardRead, status_code=status.HTTP_201_CREATED)
def create_train_card(payload: TrainCardCreate, db: Session = Depends(get_db)):
    card = TrainCard(**payload.model_dump())
    db.add(card)
    db.commit()
    db.refresh(card)
    return card


@router.put("/{train_id}", response_model=TrainCardRead)
def update_train_card(train_id: int, payload: TrainCardUpdate, db: Session = Depends(get_db)):
    card = db.get(TrainCard, train_id)
    if card is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Карточка поезда не найдена")

    for field, value in payload.model_dump(exclude_unset=True).items():
        setattr(card, field, value)

    db.commit()
    db.refresh(card)
    return card


@router.delete("/{train_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_train_card(train_id: int, db: Session = Depends(get_db)):
    card = db.get(TrainCard, train_id)
    if card is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Карточка поезда не найдена")

    db.delete(card)
    db.commit()
    return None
