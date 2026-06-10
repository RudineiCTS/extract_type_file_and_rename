import os
from src.configuration.config import TESSERACT_CMD
def verify_ocr_is_working():
    try:
        import pytesseract
        from pdf2image import convert_from_path
        from PIL import Image

        pytesseract.pytesseract.tesseract_cmd = TESSERACT_CMD

        if os.path.exists(TESSERACT_CMD):
            return True

        print(f"[AVISO] Tesseract não encontrado em: {TESSERACT_CMD}")
        return False

    except ImportError:
        print("[AVISO] Bibliotecas de OCR não instaladas.")
        return False