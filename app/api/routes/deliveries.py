from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.dependencies import get_db
from app.schemas.schemas import DeliveryResponse
from app.services.endpoint_service import get_delivery

router = APIRouter(prefix="/deliveries", tags=["Deliveries"])


@router.get("/{delivery_id}", response_model=DeliveryResponse)
async def get_delivery_status(delivery_id: int, db: AsyncSession = Depends(get_db)):
    delivery = await get_delivery(db, delivery_id)
    if not delivery:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Delivery {delivery_id} not found",
        )
    return delivery