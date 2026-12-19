from datetime import datetime

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class ServiceOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    slug: str
    description: str
    image_url: str | None = None
    display_order: int


class EnquiryCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=120)
    email: EmailStr
    phone: str | None = Field(default=None, max_length=50)
    service_interest: str | None = Field(default=None, max_length=120)
    message: str = Field(..., min_length=5, max_length=5000)


class EnquiryOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    email: str
    phone: str | None
    service_interest: str | None
    message: str
    is_read: bool
    created_at: datetime


class BusinessInfoOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    key: str
    value: str


class GalleryItemOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    description: str | None
    image_url: str
    is_before_after: bool
    service_id: int | None
