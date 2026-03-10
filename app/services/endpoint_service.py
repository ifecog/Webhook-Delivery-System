import json
from datetime import datetime, timezone

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.models import Delivery, DeliveryStatus, Endpoint, Event
from app.schemas.schemas import EndpointCreate, EventCreate


async def create_endpoint(db: AsyncSession, data: EndpointCreate) -> Endpoint:
    endpoint = Endpoint(
        url=str(data.url),
        secret=data.secret,
        event_types=",".join(data.event_types)
    )
    
    db.add(endpoint)
    await db.commit()
    await db.refresh(endpoint)
    return endpoint


async def get_endpoint(db: AsyncSession, endpoint_id: int) -> Endpoint | None:
    result = await db.execute(select(Endpoint).where(Endpoint.id == endpoint_id))
    return result.scalar_one_or_none()


async def list_endpoints(db: AsyncSession) -> list[Endpoint]:
    result = await db.execute(select(Endpoint).where(Endpoint.is_active == True))
    return list(result.scalars().all())


# -------------------- Events ---------------------

async def create_event(db: AsyncSession, data: EventCreate) -> Event:
    event = Event(
        event_type=data.event_type,
        payload=json.dumps(data.payload)
    )
    
    db.add(event)
    await db.flush() # get event id before commit
    
    # Fan out all active endpoints that subscribe to this event type
    endpoints = await list_endpoints(db)
    matching = [
        ep for ep in endpoints
        if data.event_type in [e.strip() for e in ep.event_types.split(",")]
    ]
    
    for endpoint in matching:
        delivery = Delivery(
            endpoint_id=endpoint.id,
            event_id=event.id,
            status=DeliveryStatus.pending,
            next_attempt_at=datetime.now(timezone.utc)
        )
        db.add(delivery)
        
    await db.commit()
    await db.refresh(event)
    return event


# ------------------- Delivery -------------------

async def get_delivery(db: AsyncSession, delivery_id: int) -> Delivery:
    result = await db.execute(select(Delivery).where(Delivery.id == delivery_id))
    return result.scalar_one_or_none


async def list_deliveries_for_event(db: AsyncSession, event_id: int) -> list[Delivery]:
    result = await db.execute(select(Delivery).where(Delivery.event_id == event_id))
    return list(result.scalars.all())