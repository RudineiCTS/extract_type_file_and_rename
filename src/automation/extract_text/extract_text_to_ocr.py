import sys
import pytesseract
from pdf2image import convert_from_path
from PIL import Image
from src.configuration.config import POPPLER_PATH


def extrair_texto_ocr(caminho_pdf: str, ocr_isWorkes: bool) -> str:
    """Extrai texto via OCR (fallback para PDFs escaneados)."""
    if not ocr_isWorkes:
        return ""

    texto_total = ""
    try:
        print(f"  [OCR] Convertendo páginas para imagem...")
        sys.stdout.flush()  # ← força enviar o print para o C#

        paginas = convert_from_path(caminho_pdf, dpi=200, poppler_path=POPPLER_PATH)

        for i, pagina_img in enumerate(paginas):
            print(f"  [OCR] Lendo página {i + 1}/{len(paginas)}...")
            sys.stdout.flush()  # ← força enviar o print para o C#

            try:
                texto = pytesseract.image_to_string(
                    pagina_img,
                    lang="eng",
                    timeout=30  # ← se travar, pula após 30 segundos
                )
                if texto:
                    texto_total += texto + "\n"

            except RuntimeError:
                print(f"  [AVISO] OCR timeout na página {i + 1}, pulando...")
                sys.stdout.flush()

    except Exception as e:
        print(f"  [ERRO OCR] {e}")
        sys.stdout.flush()

    return texto_total