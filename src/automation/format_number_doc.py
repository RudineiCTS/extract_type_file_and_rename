import re

def formatar_numero_nota(nome_arquivo: str) -> str:
    apenas_numeros = re.sub(r"\D", "", nome_arquivo)

    if not apenas_numeros:
        return nome_arquivo

    numero_padded = apenas_numeros.zfill(9)
    formatado = f"{numero_padded[0:3]}.{numero_padded[3:6]}.{numero_padded[6:9]}"
    return formatado
