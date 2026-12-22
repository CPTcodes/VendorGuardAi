
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.models.vendor import Vendor
from app.schemas.vendor import VendorCreate, VendorRead

router = APIRouter(
    prefix="/vendors",
    tags=["Vendors"]
)


@router.post(
    "/",
    response_model=VendorRead,
    status_code=status.HTTP_201_CREATED
)
def create_vendor(
    vendor_data: VendorCreate,
    db: Session = Depends(get_db)
):
    vendor = Vendor(**vendor_data.model_dump())

    db.add(vendor)
    db.commit()
    db.refresh(vendor)

    return vendor
