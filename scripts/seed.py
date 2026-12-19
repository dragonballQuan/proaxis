from sqlalchemy import select

from app.db.session import SessionLocal
from app.models import BusinessInfo, Service

SERVICES = [
    {
        "title": "Panel Beating",
        "slug": "panel-beating",
        "description": "Professional panel beating and dent repair services to restore your vehicle's bodywork.",
        "display_order": 1,
    },
    {
        "title": "Spray Painting",
        "slug": "spray-painting",
        "description": "High-quality spray painting and refinishing for a flawless finish.",
        "display_order": 2,
    },
    {
        "title": "Fabrication",
        "slug": "fabrication",
        "description": "Custom metal fabrication and structural repair work.",
        "display_order": 3,
    },
    {
        "title": "Chassis Work",
        "slug": "chassis-work",
        "description": "Chassis inspection, alignment, and structural straightening.",
        "display_order": 4,
    },
]

BUSINESS_INFO = {
    "company_name": "ProAxis Bodyshop",
    "address": "Southerton Yard, Harare, Zimbabwe",
    "currency": "USD",
    "payment_methods": "Cash, EFT, Direct Insurance Payments",
    "insurance_partners": "Alliance, Evolution",
}


def seed():
    db = SessionLocal()
    try:
        for item in SERVICES:
            existing = db.scalar(select(Service).where(Service.slug == item["slug"]))
            if not existing:
                db.add(Service(**item))
                print(f"Added service: {item['title']}")
            else:
                print(f"Service already exists: {item['title']}")

        for key, value in BUSINESS_INFO.items():
            existing = db.scalar(select(BusinessInfo).where(BusinessInfo.key == key))
            if not existing:
                db.add(BusinessInfo(key=key, value=value))
                print(f"Added business info: {key}")
            else:
                print(f"Business info already exists: {key}")

        db.commit()
        print("Seeding complete.")
    finally:
        db.close()


if __name__ == "__main__":
    seed()
