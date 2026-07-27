"""
Page routes for the PUP-EMP frontend prototype.

These routes only RENDER Jinja2 templates with mock data. They contain no real
business logic, auth, or persistence — every real action happens client-side as a
"TODO Flash" placeholder that a future FastAPI backend will replace.
"""

from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

from src.system.config import settings
from src.system import mock_data

router = APIRouter()

templates = Jinja2Templates(directory=str(settings.TEMPLATES_DIR))

# Shared context available to every page (site name, nav, etc.).
BASE_CONTEXT = {
    "site_name": "MRSP Event Management Platform",
    "site_short": "MRSP-EMP",
    "campus": "NCR Chapter",
}

def _ctx(**extra) -> dict:
    """Merge the shared base context with per-page extras (no `request` here —
    Starlette's TemplateResponse takes the request as its first argument)."""
    return {**BASE_CONTEXT, **extra}


@router.get("/", response_class=HTMLResponse)
def landing(request: Request):
    """Phase 1 — public landing page (hero + Discover strip)."""
    return templates.TemplateResponse(
        request,
        "public/home.html",
        _ctx(events=mock_data.EVENTS, categories=mock_data.CATEGORIES),
    )


@router.get("/login", response_class=HTMLResponse)
def login(request: Request):
    """Phase 2 — sign in + prototype-only 'Preview as' role switcher."""
    return templates.TemplateResponse(request, "auth/login.html", _ctx())


@router.get("/signup", response_class=HTMLResponse)
def signup(request: Request):
    """Phase 2 — sign up with client-side validation."""
    return templates.TemplateResponse(
        request, "auth/signup.html", _ctx(colleges=mock_data.COLLEGES)
    )


@router.get("/forgot-password", response_class=HTMLResponse)
def forgot_password(request: Request):
    """Phase 2 — minimal forgot-password page (TODO flash on submit)."""
    return templates.TemplateResponse(request, "auth/forgot_password.html", _ctx())


@router.get("/admin", response_class=HTMLResponse)
def admin_dashboard(request: Request):
    """Phase 3.1 — Admin Dashboard Home (overview cards + the organizer's events)."""
    return templates.TemplateResponse(
        request,
        "admin/dashboard.html",
        _ctx(
            organizer=mock_data.MOCK_ORGANIZER,
            events=mock_data.ORGANIZER_EVENTS,
            stats=mock_data.organizer_stats(),
            status_labels=mock_data.EVENT_STATUS_LABELS,
        ),
    )


# --- Placeholder destinations so role-routing links resolve until later phases ---


@router.get("/admin/events/create", response_class=HTMLResponse)
def admin_create_event_placeholder(request: Request):
    """Target of the dashboard's 'Create Event' button (wizard is Phase 3.2)."""
    return templates.TemplateResponse(
        request,
        "public/placeholder.html",
        _ctx(
            page_title="Create Event",
            phase="Phase 3.2 — Create/Edit Event Wizard",
        ),
    )


@router.get("/admin/events/{event_id}", response_class=HTMLResponse)
def admin_event_placeholder(request: Request, event_id: int):
    """Target of a dashboard event row (manage screens are Phase 3.3 / 3.4)."""
    return templates.TemplateResponse(
        request,
        "public/placeholder.html",
        _ctx(
            page_title="Manage Event",
            phase="Phase 3.3 — Manage Attendees",
        ),
    )


@router.get("/discover", response_class=HTMLResponse)
def discover_placeholder(request: Request):
    """Participant landing target (real Discover arrives in Phase 4)."""
    return templates.TemplateResponse(
        request,
        "public/placeholder.html",
        _ctx(
            page_title="Discover Events",
            phase="Phase 4 — Participant Experience",
        ),
    )
