
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.api.vendors import router as vendor_router
from app.database.base import Base
from app.database.session import engine

# Import models so SQLAlchemy registers their tables.
from app.models.vendor import Vendor


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(
    title="VendorGuard AI",
    description="Enterprise Vendor Risk Intelligence Platform",
    version="0.1.0",
    lifespan=lifespan
)

app.include_router(vendor_router)


@app.get("/health")
def health_check():
    return {"status": "healthy"}
