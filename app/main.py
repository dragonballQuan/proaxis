from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from sqlalchemy import select

from app.api.routes.public import router as public_router
from app.core.config import settings
from app.db.session import SessionLocal
from app.models import GalleryItem, Service

BASE_DIR = Path(__file__).resolve().parent
templates = Jinja2Templates(directory=str(BASE_DIR / "templates"))

app = FastAPI(
    title=settings.app_name,
    docs_url="/docs",
    redoc_url="/redoc",
)

origins = [o.strip() for o in settings.cors_origins.split(",") if o.strip()]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount("/static", StaticFiles(directory=str(BASE_DIR / "static")), name="static")
app.include_router(public_router)


@app.get("/api/health")
def health():
    return {"status": "ok", "service": settings.app_name}


def get_services():
    db = SessionLocal()
    try:
        return db.scalars(
            select(Service).where(Service.is_active.is_(True)).order_by(Service.display_order)
        ).all()
    finally:
        db.close()


@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    services = get_services()
    return templates.TemplateResponse(
        request, "index.html", {"services": services, "year": 2026}
    )


@app.get("/services", response_class=HTMLResponse)
def services_page(request: Request):
    services = get_services()
    return templates.TemplateResponse(
        request, "services.html", {"services": services, "year": 2026}
    )


@app.get("/about", response_class=HTMLResponse)
def about_page(request: Request):
    return templates.TemplateResponse(
        request, "about.html", {"year": 2026}
    )


@app.get("/process", response_class=HTMLResponse)
def process_page(request: Request):
    return templates.TemplateResponse(
        request, "process.html", {"year": 2026}
    )


@app.get("/gallery", response_class=HTMLResponse)
def gallery_page(request: Request):
    db = SessionLocal()
    try:
        items = db.scalars(
            select(GalleryItem)
            .where(GalleryItem.is_published.is_(True))
            .order_by(GalleryItem.id.desc())
        ).all()
    finally:
        db.close()
    return templates.TemplateResponse(
        request, "gallery.html", {"items": items, "year": 2026}
    )


@app.get("/contact", response_class=HTMLResponse)
def contact_page(request: Request):
    services = get_services()
    return templates.TemplateResponse(
        request, "contact.html", {"services": services, "year": 2026}
    )
