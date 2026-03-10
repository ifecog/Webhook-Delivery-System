from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.dependencies import get_db
from app.schemas.schemas import EndpointCreate, EndpointResponse
from app.services.endpoint_service import create_endpoint, get_endpoint, list_endpoints

router = APIRouter(prefix="/endpoints", tags=["Endpoints"])


@router.post('/', response_model=EndpointResponse, status_code=status.HTTP_201_CREATED)
async def register_endpoint(data: EndpointCreate, db: AsyncSession = Depends(get_db)):
    return await create_endpoint(db, data)


@router.get('/', response_model=list[EndpointResponse])
async def get_endpoints(db: AsyncSession = Depends(get_db)):
    return await list_endpoints(db)


@router.get('/{endpoint_id}', response_model=EndpointResponse)
async def get_endpoint(endpoint_id: int, db: AsyncSession = Depends(get_db)):
    endpoint = await get_endpoint(db, endpoint_id)
    if not endpoint:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Enpoint ID {endpoint_id} not found."
        )
    return endpoint