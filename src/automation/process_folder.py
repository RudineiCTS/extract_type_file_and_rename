import os
import sys
from src.automation.extract_text.extract_text_main import extrair_texto_pdf
from src.automation.identify_type_doc import identificar_tipo_nota
from src.automation.rename_file import renomear_arquivo
from src.automation.name_formated_generate import gerar_nome_formatado



def processar_pasta(caminho_pasta: str, ocr_isWorkes:bool):

    if not os.path.isdir(caminho_pasta):
        print(f"\n[ERRO] Pasta não encontrada: {caminho_pasta}")
        sys.exit(1)

    arquivos_pdf = [
        f for f in os.listdir(caminho_pasta)
        if f.lower().endswith(".pdf")
    ]

    if not arquivos_pdf:
        print(f"\n[AVISO] Nenhum arquivo PDF encontrado em: {caminho_pasta}")
        sys.exit(0)

    print(f"\n{'='*60}")
    print(f"  CLASSIFICADOR DE NOTAS FISCAIS")
    print(f"{'='*60}")
    print(f"  Pasta  : {caminho_pasta}")
    print(f"  PDFs   : {len(arquivos_pdf)} arquivo(s) encontrado(s)")
    print(f"{'='*60}\n")

    resultados = []

    for nome_arquivo in sorted(arquivos_pdf):
        caminho_completo = os.path.join(caminho_pasta, nome_arquivo)
        nome_sem_extensao = os.path.splitext(nome_arquivo)[0]

        print(f"  Processando: {nome_arquivo}")
        sys.stdout.flush()
        texto, metodo = extrair_texto_pdf(caminho_completo,ocr_isWorkes)

        if not texto.strip():
            print(f"  [AVISO] PDF sem texto extraível (pode ser escaneado)\n")
            resultados.append({
                "arquivo": nome_arquivo,
                "tipo": "NÃO IDENTIFICADO",
                "nome_formatado": "-",
                "renomeado": False,
                "status": "sem_texto"
            })
            continue

        tipo = identificar_tipo_nota(texto)

        if tipo:
            nome_formatado = gerar_nome_formatado(tipo, nome_sem_extensao)
            renomeado = renomear_arquivo(caminho_pasta, nome_arquivo, nome_formatado)

            print(f"  ✔ Tipo     : {tipo}")
            print(f"  ✔ Resultado: {nome_formatado}.pdf  {'(renomeado)' if renomeado else '(já existia)'}\n")

            resultados.append({
                "arquivo": nome_arquivo,
                "tipo": tipo,
                "nome_formatado": nome_formatado,
                "renomeado": renomeado,
                "status": "ok"
            })
        else:
            print(f"  ✘ Tipo     : NÃO IDENTIFICADO\n")
            resultados.append({
                "arquivo": nome_arquivo,
                "tipo": "NÃO IDENTIFICADO",
                "nome_formatado": "-",
                "renomeado": False,
                "status": "nao_identificado"
            })

    # ─── Relatório Final ──────────────────────────────────────────────────────
    print(f"\n{'='*60}")
    print(f"  RELATÓRIO FINAL")
    print(f"{'='*60}")
    print(f"  {'ARQUIVO ORIGINAL':<30} {'TIPO':<8} {'NOVO NOME'}")
    print(f"  {'-'*56}")

    total_nfe   = 0
    total_nfse  = 0
    total_erro  = 0
    total_renomeados = 0

    for r in resultados:
        print(f"  {r['arquivo']:<30} {r['tipo']:<8} {r['nome_formatado']}")
        if r["tipo"] == "NFe":
            total_nfe += 1
        elif r["tipo"] == "NFSe":
            total_nfse += 1
        else:
            total_erro += 1
        if r.get("renomeado"):
            total_renomeados += 1

    print(f"\n{'='*60}")
    print(f"  Total NFe             : {total_nfe}")
    print(f"  Total NFSe            : {total_nfse}")
    print(f"  Não identificados     : {total_erro}")
    print(f"  Total renomeados      : {total_renomeados}")
    print(f"  Total processados     : {len(resultados)}")
    print(f"{'='*60}\n")