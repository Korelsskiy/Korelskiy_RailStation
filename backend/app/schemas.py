from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

TrainDirection = Literal["arrival", "departure"]
TrainStatus = Literal["по расписанию", "регистрация", "посадка", "прибыл", "отправлен", "задержан", "отменен"]


class TrainCardBase(BaseModel):
    train_number: str = Field(..., min_length=1, max_length=20, examples=["016Й"])
    train_name: str | None = Field(None, max_length=100, examples=["Двухэтажный состав"])
    direction: TrainDirection = Field(..., examples=["departure"])
    origin_station: str = Field(..., min_length=1, max_length=120, examples=["Москва (Казанский вокзал)"])
    destination_station: str = Field(..., min_length=1, max_length=120, examples=["Самара"])
    intermediate_stations: str | None = Field(None, examples=["Рязань-2, Пенза, Сызрань"])
    scheduled_time: datetime
    actual_time: datetime | None = None
    platform: str | None = Field(None, max_length=20, examples=["Платформа 6"])
    track_number: str | None = Field(None, max_length=20, examples=["Путь 10"])
    status: TrainStatus = "по расписанию"
    train_type: str | None = Field(None, max_length=80, examples=["двухэтажный состав"])
    carrier: str | None = Field(None, max_length=120, examples=["ФПК"])
    notes: str | None = Field(None, max_length=500)


class TrainCardCreate(TrainCardBase):
    pass


class TrainCardUpdate(BaseModel):
    train_number: str | None = Field(None, min_length=1, max_length=20)
    train_name: str | None = Field(None, max_length=100)
    direction: TrainDirection | None = None
    origin_station: str | None = Field(None, min_length=1, max_length=120)
    destination_station: str | None = Field(None, min_length=1, max_length=120)
    intermediate_stations: str | None = None
    scheduled_time: datetime | None = None
    actual_time: datetime | None = None
    platform: str | None = Field(None, max_length=20)
    track_number: str | None = Field(None, max_length=20)
    status: TrainStatus | None = None
    train_type: str | None = Field(None, max_length=80)
    carrier: str | None = Field(None, max_length=120)
    notes: str | None = Field(None, max_length=500)


class TrainCardRead(TrainCardBase):
    id: int
    created_at: datetime | None = None
    updated_at: datetime | None = None

    model_config = ConfigDict(from_attributes=True)
