"""Module 1: read bills (English + Hindi) and pull out key fields."""
import re
from PIL import Image
import pytesseract

# Hindi keywords alongside English ones
PATTERNS = {
    "electricity": r"(\d[\d,\.]*)\s*(?:kwh|units|यूनिट)",
    "diesel": r"(\d[\d,\.]*)\s*(?:litres?|ltrs?|l\b|लीटर)",
    "amount": r"(?:total|amount|कुल|राशि)[^\d]{0,15}(\d[\d,\.]*)",
    "date": r"(\d{1,2}[/-]\d{1,2}[/-]\d{2,4})",
}


def ocr_image(path: str) -> str:
    # Needs Tesseract with Hindi data ("hin") installed
    return pytesseract.image_to_string(Image.open(path), lang="eng+hin")


def parse_text(text: str) -> dict:
    out = {}
    low = text.lower()
    for key, pat in PATTERNS.items():
        m = re.search(pat, low)
        if m:
            out[key] = m.group(1).replace(",", "")
    return out


def read_bill(path: str) -> dict:
    return parse_text(ocr_image(path))
