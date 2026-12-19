from fastapi import APIRouter, Depends, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models import BusinessInfo, Enquiry, GalleryItem, Service
from app.schemas import (
    BusinessInfoOut,
    EnquiryCreate,
    EnquiryOut,
    GalleryItemOut,
    ServiceOut,
)
from app.services.email import send_enquiry_notification

router = APIRouter(prefix="/api", tags=["public"])


@router.get("/services", response_model=list[ServiceOut])
def list_services(db: Session = Depends(get_db)):
    stmt = (
        select(Service)
        .where(Service.is_active.is_(True))
        .order_by(Service.display_order)
    )
    return db.scalars(stmt).all()


@router.get("/business-info", response_model=list[BusinessInfoOut])
def get_business_info(db: Session = Depends(get_db)):
    return db.scalars(select(BusinessInfo)).all()


@router.get("/gallery", response_model=list[GalleryItemOut])
def list_gallery(db: Session = Depends(get_db)):
    stmt = (
        select(GalleryItem)
        .where(GalleryItem.is_published.is_(True))
        .order_by(GalleryItem.id.desc())
    )
    return db.scalars(stmt).all()


@router.post(
    "/enquiries",
    response_model=EnquiryOut,
    status_code=status.HTTP_201_CREATED,
)
def create_enquiry(payload: EnquiryCreate, db: Session = Depends(get_db)):
    enquiry = Enquiry(
        name=payload.name,
        email=payload.email,
        phone=payload.phone,
        service_interest=payload.service_interest,
        message=payload.message,
    )
    db.add(enquiry)
    db.commit()
    db.refresh(enquiry)

    send_enquiry_notification(
        {
            "name": enquiry.name,
            "email": enquiry.email,
            "phone": enquiry.phone,
            "service_interest": enquiry.service_interest,
            "message": enquiry.message,
        }
    )
    return enquiry


@router.get("/enquiries", response_model=list[EnquiryOut])
def list_enquiries(db: Session = Depends(get_db)):
    stmt = select(Enquiry).order_by(Enquiry.created_at.desc())
    return db.scalars(stmt).all()
