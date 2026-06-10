import pdfplumber

def extrair_texto_pdfplumber(caminho_pdf: str) -> str:    
    texto_total = ""
    try:
        with pdfplumber.open(caminho_pdf) as pdf:
            for pagina in pdf.pages:
                texto = pagina.extract_text()
                if texto:
                    texto_total += texto + "\n"
    except Exception as e:
        print(f"  [ERRO pdfplumber] {e}")
    return texto_total
