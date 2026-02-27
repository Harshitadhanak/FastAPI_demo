from fastapi import FastAPI
from app.api.v1.routes import auth, users
from app.db.base import Base
from app.db.session import engine
from app.core.config import get_settings   # ✅ add this


def create_app() -> FastAPI:
    app = FastAPI(title="User Service", version="1.0.0")

    # Routers
    app.include_router(users.router, prefix="/api/v1/users", tags=["users"])
    app.include_router(auth.router, prefix="/api/v1/auth", tags=["auth"])
    
    @app.on_event("startup")
    async def create_tables():
        async with engine.begin() as conn:
            await conn.run_sync(Base.metadata.create_all)

    return app


app = create_app()