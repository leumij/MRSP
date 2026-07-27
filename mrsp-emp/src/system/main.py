from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from starlette.middleware.sessions import SessionMiddleware

from src.system.config import settings
from src.system.api.pages import router as pages_router
from src.system.api.auth.auth import router as auth_router
from src.system.database import Base, engine
from src.system.models import user

app = FastAPI(title="PUP Event Management Platform")

# Signed, http-only session cookie. Set https_only=True once deployed behind TLS.
app.add_middleware(
    SessionMiddleware,
    secret_key=settings.SECRET_KEY,
    https_only=False,
    same_site="lax",
)

# Serve CSS / JS / images / fonts from /static.
app.mount("/static", StaticFiles(directory=str(settings.STATIC_DIR)), name="static")

# Frontend page routes (Jinja2-rendered).
app.include_router(pages_router)

Base.metadata.create_all(bind=engine)

app.include_router(auth_router)


@app.get("/health")
def health():
    return {"System Health Check": "Running"}
