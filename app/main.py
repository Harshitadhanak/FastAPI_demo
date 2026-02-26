from fastapi import FastAPI
from app.api.v1.routes import users
from app.db.base import Base
from app.db.session import engine


def create_app() -> FastAPI:
    app = FastAPI(title="User Service", version="1.0.0")

    # Routers
    app.include_router(users.router, prefix="/api/v1/users", tags=["users"])

    # Create tables on startup
    @app.on_event("startup")
    async def create_tables():
        async with engine.begin() as conn:
            await conn.run_sync(Base.metadata.create_all)

    return app


app = create_app()