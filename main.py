import sys
import io
from src.automation.process_folder import processar_pasta
from src.service.ocr_service import verify_ocr_is_working
from src.configuration.config import PASTA

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

# ─── Entry point ──────────────────────────────────────────────────────────────
OCR_DISPONIVEL = verify_ocr_is_working()

if not OCR_DISPONIVEL:
    print("Não foi possivel iniciar OCR")

 
if __name__ == "__main__":
    # Usa argumento do terminal se informado, senão usa a variável PASTA
    caminho = sys.argv[1] if len(sys.argv) > 1 else PASTA
    processar_pasta(caminho, OCR_DISPONIVEL)