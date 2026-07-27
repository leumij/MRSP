from pathlib import Path
from pydantic_settings import BaseSettings

ROOT_DIR = Path(__file__).resolve().parent.parent.parent

class Settings(BaseSettings):
    # Paths
    STATIC_DIR: Path = ROOT_DIR / "static"
    CERT_TEMPLATE_DIR: Path = ROOT_DIR / "static" / "images" / "certificate_template"
    FONT_DIR: Path = ROOT_DIR / "static" / "fonts" / "Dancing_Script"
    OUTPUT_DIR: Path = ROOT_DIR / "storage" / "certificates"
    UPLOAD_DIR: Path = ROOT_DIR / "storage" / "uploads"
    TEMPLATES_DIR: Path = ROOT_DIR / "templates"

    # DB Path
    DATABASE_URL: str = f"sqlite:///{ROOT_DIR / 'pup_emp.db'}"

    # QR Database (should be unique for every certificate)
    CERTIFICATION_QR_URL: str = "https://example.com/"

    # Signs the session cookie. Override in .env for anything but local dev —
    SECRET_KEY: str = "dev-only-change-me"

settings = Settings()