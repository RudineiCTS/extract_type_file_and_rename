from src.automation.format_number_doc import formatar_numero_nota

def gerar_nome_formatado(tipo: str, nome_arquivo: str) -> str:
    numero_formatado = formatar_numero_nota(nome_arquivo)
    return f"{tipo}_{numero_formatado}"
