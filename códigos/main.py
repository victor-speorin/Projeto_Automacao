import time

import CSV
import emails
import navegador
import ranking
import vendas
from config import (
    ABRIR_NAVEGADOR,
    PASTA_EMAILS,
    PASTA_RESULTADOS,
    PASTA_VENDAS,
    TEMPO_VISUALIZACAO_NAVEGADOR,
    URL_PRECOS,
)


def criar_pasta_resultados():
    PASTA_RESULTADOS.mkdir(exist_ok=True)


def salvar_resultados(vendas_consolidadas, resumos, ranking_filiais, ranking_produtos, filial_produto):
    CSV.salvar_em_csv(
        vendas_consolidadas,
        ["data", "filial_id", "filial_nome", "produto_canonico", "valor_total_brl", "volume_estimado_litros"],
        PASTA_RESULTADOS / "vendas_consolidadas_marco2025.csv",
    )

    CSV.salvar_em_csv(
        resumos,
        ["filial_id", "filial_nome", "resumo", "alertas", "sentimento_geral"],
        PASTA_RESULTADOS / "resumo_gerentes_marco2025.csv",
    )

    CSV.salvar_em_csv(
        ranking_filiais,
        ["posicao", "filial_id", "filial_nome", "faturamento_total_brl"],
        PASTA_RESULTADOS / "ranking_filiais_marco2025.csv",
    )

    CSV.salvar_em_csv(
        ranking_produtos,
        ["posicao", "produto_canonico", "faturamento_total_brl"],
        PASTA_RESULTADOS / "ranking_produtos_marco2025.csv",
    )

    CSV.salvar_em_csv(
        filial_produto,
        ["filial_id", "filial_nome", "produto_canonico", "faturamento_total_brl"],
        PASTA_RESULTADOS / "faturamento_filial_produto_marco2025.csv",
    )


def executar_case():
    criar_pasta_resultados()

    print("\nAbrindo o navegador para coletar os preços de referência...")
    driver = navegador.iniciar_navegador(headless=not ABRIR_NAVEGADOR)

    try:
        precos = navegador.coletar_precos(driver, URL_PRECOS)
        if ABRIR_NAVEGADOR and TEMPO_VISUALIZACAO_NAVEGADOR > 0:
            time.sleep(TEMPO_VISUALIZACAO_NAVEGADOR)
    finally:
        # aqui eu garanto que o navegador vai fechar mesmo se der erro na coleta, evitando processos zumbis
        driver.quit()

    print("Preços coletados com sucesso.")

    print("\nConsolidando os arquivos de vendas...")
    vendas_consolidadas = vendas.consolidar_vendas(PASTA_VENDAS, precos)

    print("Resumindo os e-mails dos gerentes...")
    resumos = emails.resumir_emails(PASTA_EMAILS)

    print("Gerando rankings de faturamento...")
    ranking_filiais = ranking.ranking_por_filial(vendas_consolidadas)
    ranking_produtos = ranking.ranking_por_produto(vendas_consolidadas)
    filial_produto = ranking.faturamento_filial_produto(vendas_consolidadas)

    salvar_resultados(vendas_consolidadas, resumos, ranking_filiais, ranking_produtos, filial_produto)

    print(f"\nProcesso finalizado. Arquivos salvos na pasta: {PASTA_RESULTADOS}")


if __name__ == "__main__":
    executar_case()
