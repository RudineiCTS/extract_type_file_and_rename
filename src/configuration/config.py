import os

def encontrar_tesseract() -> str:
    caminhos = [
        os.path.join(os.environ.get("LOCALAPPDATA", ""), "Programs", "Tesseract-OCR", "tesseract.exe"),
        r"C:\Program Files\Tesseract-OCR\tesseract.exe",
        r"C:\Program Files (x86)\Tesseract-OCR\tesseract.exe",
    ]

    for caminho in caminhos:
        if os.path.exists(caminho):
            return caminho

    return ""

# ─── Configuração ─────────────────────────────────────────────────────────────

PASTA         = r"\\SRVTOTVS-056VM\renomear_notas"
TESSERACT_CMD = encontrar_tesseract()
POPPLER_PATH  = r"C:\GS300GP\poppler-26.02.0\Library\bin"

# ─── Palavras-chave para identificação ────────────────────────────────────────

PALAVRAS_NFE  = ["NF-E", "NFE", "NF-e", "NFe", "Nfe", "nfe", "DANFE"]
PALAVRAS_NFSE = ["NFS-E", "NFSE", "NFS-e", "NFSe", "nfse", "Nota Fiscal de Serviço"]