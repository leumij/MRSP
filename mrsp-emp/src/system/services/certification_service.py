# Modules and libraries
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import qrcode   
import os

# Local paths
from src.system.config import settings

# Path constants
CERT_DIR = settings.CERT_TEMPLATE_DIR
FONT_DIR = settings.FONT_DIR
OUTPUT_DIR = settings.OUTPUT_DIR
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

QR_URL = settings.CERTIFICATION_QR_URL


def certification(names):

    def qr_generation(url):
        """Generate a QR code image from a URL and return it as a PIL Image."""
        qr = qrcode.QRCode(
            version=1,               # Size of QR (1 = 21x21 modules, auto-grows if needed)
            error_correction=qrcode.constants.ERROR_CORRECT_L,
            box_size=10,              # Pixels per module box
            border=4,                 # White border thickness (modules)
        )
        qr.add_data(url)
        qr.make(fit=True)            # fit=True auto-picks the smallest version that fits

        qr_image = qr.make_image(fill_color="black", back_color="white").convert("RGBA")
        return qr_image

    # Find the certificate template image (png OR jpg OR jpeg)
    cert_file = None
    for pattern in ("*.png", "*.jpg", "*.jpeg"):
        matches = list(CERT_DIR.glob(pattern))
        if matches:
            cert_file = matches[0]
            break

    if cert_file is None:
        raise FileNotFoundError(f"No certificate template (.png/.jpg/.jpeg) found in {CERT_DIR}")

    # Find the font file
    font_file = None
    for font in FONT_DIR.glob("*.ttf"):
        print(font.name)
        if font.name == "DancingScript-Regular.ttf":
            font_file = font
            break

    if font_file is None:
        raise FileNotFoundError(f"No .ttf font found in {FONT_DIR}")

    print(f"Using certificate template: {cert_file}")
    print(f"Using font: {font_file}")

    # Generate the QR code once (same URL for all certificates)
    qr_image = qr_generation(QR_URL)

    for index, name in enumerate(names, start=1):
        certificate_template = Image.open(cert_file)
        draw = ImageDraw.Draw(certificate_template)
        font = ImageFont.truetype(str(font_file), 100)

        # CENTER THE NAME 
        text_bbox = draw.textbbox((0, 0), name, font=font)  # returns (left, top, right, bottom)
        text_width = text_bbox[2] - text_bbox[0]

        # Center horizontally: (template width - text width) / 2
        cert_width = certificate_template.width
        x = (cert_width - text_width) // 2
        y = 680  # vertical position stays fixed

        draw.text((x, y), name, fill="black", font=font)

        # --- PASTE THE QR CODE ---
        # Resize QR to your liking, then paste it wherever you want
        qr_resized = qr_image.resize((200, 200))  # Adjust size as needed
        qr_x = 100   # <-- Change these to position the QR code
        qr_y = 100   # <-- You said you'll manually position it
        certificate_template.paste(qr_resized, (qr_x, qr_y), qr_resized)

        pdf_path = OUTPUT_DIR / f"{name}.pdf"
        certificate_template.convert('RGB').save(pdf_path)

        print(f'{index}, Certificate generated for {name}')


if __name__ == '__main__':

    names = [
        "Carl Sebastian E. Barcelona",
        "Ma. Kristina V. Veronde",
        "Halyana I. Lamo",
    ]

    certification(names)