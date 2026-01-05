from fastapi import APIRouter
from app.api.endpoints import auth, users, ml, strategy, watchlist, scanner

api_router = APIRouter()
api_router.include_router(auth.router, tags=["login"])
api_router.include_router(users.router, prefix="/users", tags=["users"])
api_router.include_router(ml.router, prefix="/ml", tags=["ml"])
api_router.include_router(strategy.router, prefix="/strategy", tags=["strategy"])
api_router.include_router(watchlist.router, prefix="/watchlist", tags=["watchlist"])
api_router.include_router(scanner.router, prefix="/market", tags=["market"])
