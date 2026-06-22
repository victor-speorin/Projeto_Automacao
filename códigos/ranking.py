from collections import defaultdict


def ranking_por_filial(vendas):
    totais = defaultdict(float)
    # uso defaultdict para evitar ter que verificar se a chave já existe antes de somar,

    for venda in vendas:
        chave = (venda["filial_id"], venda["filial_nome"])
        totais[chave] += float(venda["valor_total_brl"])

    ranking = []
    ordenado = sorted(totais.items(), key=lambda item: item[1], reverse=True)
    # aqui eu ordeno o dicionário de totais por valor total, do maior para o menor,
    # usando a função sorted e uma lambda para pegar o valor da tupla.

    for posicao, ((filial_id, filial_nome), total) in enumerate(ordenado, start=1):
        ranking.append({
            "posicao": posicao,
            "filial_id": filial_id,
            "filial_nome": filial_nome,
            "faturamento_total_brl": f"{total:.2f}",
        })

    return ranking


def ranking_por_produto(vendas):
    totais = defaultdict(float)

    for venda in vendas:
        totais[venda["produto_canonico"]] += float(venda["valor_total_brl"])

    ranking = []
    ordenado = sorted(totais.items(), key=lambda item: item[1], reverse=True)

    for posicao, (produto, total) in enumerate(ordenado, start=1):
        ranking.append({
            "posicao": posicao,
            "produto_canonico": produto,
            "faturamento_total_brl": f"{total:.2f}",
        })

    return ranking


def faturamento_filial_produto(vendas):
    totais = defaultdict(float)

    for venda in vendas:
        chave = (
            venda["filial_id"],
            venda["filial_nome"],
            venda["produto_canonico"],
        )
        totais[chave] += float(venda["valor_total_brl"])
    # aqui eu crio uma chave composta por filial_id, filial_nome e produto_canonico para somar o faturamento
    # específico de cada combinação, usando o mesmo padrão de defaultdict para facilitar a soma.

    linhas = []

    for (filial_id, filial_nome, produto), total in sorted(totais.items()):
        linhas.append({
            "filial_id": filial_id,
            "filial_nome": filial_nome,
            "produto_canonico": produto,
            "faturamento_total_brl": f"{total:.2f}",
        })

    return linhas
