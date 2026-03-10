from datetime import datetime
from typing import Any

from pydantic import BaseModel, HttpUrl, field_validator

from app.models.models import DeliveryStatus


class EndpointCreate(BaseModel):
    url: HttpUrl
    secret: str
    event_types: list[str]

    @field_validator("event_types")
    @classmethod
    def event_types_not_empty(cls, v: list[str]) -> list[str]:
        if not v:
            raise ValueError("event_types must contain at least one event type")
        return v


class EndpointResponse(BaseModel):
    id: int
    url: str
    event_types: list[str]
    is_active: bool
    created_at: datetime

    @field_validator("event_types", mode="before")
    @classmethod
    def parse_event_types(cls, v: Any) -> list[str]:
        if isinstance(v, str):
            return [e.strip() for e in v.split(",")]
        return v

    model_config = {"from_attributes": True}


class EventCreate(BaseModel):
    event_type: str
    payload: dict[str, Any]


class EventResponse(BaseModel):
    id: int
    event_type: str
    payload: dict[str, Any]
    created_at: datetime

    @field_validator("payload", mode="before")
    @classmethod
    def parse_payload(cls, v: Any) -> dict[str, Any]:
        if isinstance(v, str):
            import json
            return json.loads(v)
        return v

    model_config = {"from_attributes": True}



class DeliveryResponse(BaseModel):
    id: int
    endpoint_id: int
    event_id: int
    status: DeliveryStatus
    attempts: int
    next_attempt_at: datetime
    last_error: str | None
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}