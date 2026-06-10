from src.automation.extract_text.extract_text_to_pdf import extrair_texto_pdfplumber
from src.automation.extract_text.extract_text_to_ocr import extrair_texto_ocr

def extrair_texto_pdf(caminho_pdf: str, ocr_isWorkes:bool) -> tuple[str, str]:
    """
    Tenta extrair texto com pdfplumber primeiro.
    Se não encontrar conteúdo, usa OCR como fallback.
    Retorna (texto, metodo_usado).
    """
    texto = extrair_texto_pdfplumber(caminho_pdf)

    if texto.strip():
        return texto, "pdfplumber"

    if ocr_isWorkes:
        print(f"  [INFO] Texto não encontrado, tentando OCR...")
        texto = extrair_texto_ocr(caminho_pdf,ocr_isWorkes )
        return texto, "OCR"

    return "", "nenhum"
