from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.dependencies import get_db
from app.schemas.schemas import EventCreate, EventResponse, DeliveryResponse
from app.services.endpoint_service import create_event, list_deliveries_for_event

router = APIRouter(prefix="/events", tags=["Events"])


@router.post('/', response_model=EventResponse, status_code=status.HTTP_201_CREATED)
async def receive_event(data: EventCreate, db: AsyncSession = Depends(get_db)):
    return await create_event(db, data)


@router.get('/{event_id}/deliveries', response_model=list[DeliveryResponse])
async def get_event_deliveries(event_id: int, db: AsyncSession = Depends(get_db)):
    deliveries =  await list_deliveries_for_event(db, event_id)
    if not deliveries:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Deliveries not found for event with ID {event_id}"
        )
    return deliveries