import logging
from typing import Optional
from fastapi import APIRouter, Depends, BackgroundTasks, Header

from fastapi_pagination import Page, Params
from sqlalchemy.future import select
from sqlalchemy.sql import asc, desc
from fastapi_pagination.ext.sqlalchemy import paginate

from sqlalchemy.ext.asyncio import AsyncSession

from app.db.database import get_session
from app.models.core import Location

logger = logging.getLogger(__name__)
router = APIRouter(tags=["location"])

from . import schema

@router.post("", response_model=Location)
async def post_location(
    location: schema.CreateLocationRequest,
    background_tasks: BackgroundTasks,
    db: AsyncSession = Depends(get_session),
    authorization: Optional[str] = Header(None)
) -> Location:
    
    location = Location(
        name=location.name,
        street=location.street,
        number=location.number,
    )

    db.add(location)
    await db.flush()
    await db.commit()
    return location


@router.get("",
    response_model=Page[Location],
)
async def get_runs(
    db: AsyncSession = Depends(get_session),
    params: Params = Depends(),
    authorization: Optional[str] = Header(None)
) -> Page[Location]:
    res = await paginate(
        db,
        query=(
            select(Location)
            .order_by(desc("created_at"))
        ),
        params=params
    )

    return res