import pytesseract
from pdf2image import convert_from_path
from PIL import Image
from src.configuration.config import POPPLER_PATH


def extrair_texto_ocr(caminho_pdf: str, ocr_isWorkes:bool) -> str:
    """Extrai texto via OCR (fallback para PDFs escaneados)."""
    if not ocr_isWorkes:
        return ""

    texto_total = ""
    try:
        print(f"  [OCR] Convertendo páginas para imagem...")        
        paginas = convert_from_path(caminho_pdf, dpi=200, poppler_path=POPPLER_PATH)

        for i, pagina_img in enumerate(paginas):
            print(f"  [OCR] Lendo página {i + 1}/{len(paginas)}...")
            texto = pytesseract.image_to_string(pagina_img, lang="eng")
            if texto:
                texto_total += texto + "\n"

    except Exception as e:
        print(f"  [ERRO OCR] {e}")

    return texto_total
