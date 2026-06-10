from src.configuration.config import PALAVRAS_NFE, PALAVRAS_NFSE

def identificar_tipo_nota(texto: str) -> str | None:
    texto_upper = texto.upper()

    for palavra in PALAVRAS_NFSE:
        if palavra.upper() in texto_upper:
            return "NFSe"

    for palavra in PALAVRAS_NFE:
        if palavra.upper() in texto_upper:
            return "NFe"

    return None
