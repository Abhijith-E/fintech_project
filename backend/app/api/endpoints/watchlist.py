from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app import schemas
from app.api import deps
from app.db import models

router = APIRouter()

@router.get("/", response_model=List[schemas.Watchlist])
def read_watchlist(
    db: Session = Depends(deps.get_db),
    current_user: models.User = Depends(deps.get_current_user),
    skip: int = 0,
    limit: int = 100,
) -> Any:
    """
    Retrieve user's watchlist.
    """
    watchlist = (
        db.query(models.Watchlist)
        .filter(models.Watchlist.user_id == current_user.id)
        .offset(skip)
        .limit(limit)
        .all()
    )
    return watchlist

@router.post("/", response_model=schemas.Watchlist)
def add_to_watchlist(
    *,
    db: Session = Depends(deps.get_db),
    watchlist_in: schemas.WatchlistCreate,
    current_user: models.User = Depends(deps.get_current_user),
) -> Any:
    """
    Add a ticker to the watchlist.
    """
    # Check if already exists
    existing = (
        db.query(models.Watchlist)
        .filter(
            models.Watchlist.user_id == current_user.id,
            models.Watchlist.ticker == watchlist_in.ticker
        )
        .first()
    )
    if existing:
        return existing

    item = models.Watchlist(
        user_id=current_user.id,
        ticker=watchlist_in.ticker
    )
    db.add(item)
    db.commit()
    db.refresh(item)
    return item

@router.delete("/{ticker}", response_model=schemas.Watchlist)
def remove_from_watchlist(
    *,
    db: Session = Depends(deps.get_db),
    ticker: str,
    current_user: models.User = Depends(deps.get_current_user),
) -> Any:
    """
    Remove a ticker from the watchlist.
    """
    item = (
        db.query(models.Watchlist)
        .filter(
            models.Watchlist.user_id == current_user.id,
            models.Watchlist.ticker == ticker
        )
        .first()
    )
    if not item:
        raise HTTPException(status_code=404, detail="Ticker not found in watchlist")

    db.delete(item)
    db.commit()
    return item
