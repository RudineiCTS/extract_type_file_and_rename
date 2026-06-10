import os

def renomear_arquivo(caminho_pasta: str, nome_atual: str, novo_nome: str) -> bool:
    """Renomeia o arquivo na pasta. Retorna True se sucesso."""
    caminho_atual = os.path.join(caminho_pasta, nome_atual)
    caminho_novo  = os.path.join(caminho_pasta, novo_nome + ".pdf")

    # Evita sobrescrever arquivo já existente
    if os.path.exists(caminho_novo):
        print(f"  [AVISO] Já existe um arquivo com o nome '{novo_nome}.pdf', pulando renomeação.")
        return False

    os.rename(caminho_atual, caminho_novo)
    return True
