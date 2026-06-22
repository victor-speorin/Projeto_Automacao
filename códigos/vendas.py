import csv
import re

from config import FILIAIS, MAPA_PRODUTOS


def identificar_filial(nome_arquivo):
    resultado = re.search(r"F\d{3}", nome_arquivo)
    # uso a biblioteca re para procurar no nome do arquivo um padrão F + 3 inteiros

    if not resultado:
        raise ValueError(f"Nao foi possivel identificar a filial em {nome_arquivo}")

    return resultado.group(0)
    # o group(0) é para retornar apenas a parte que corresponde ao padrão encontrado,
    # já que o objeto em si é do tipo re.Match e contém outras informações.


def normalizar_produto(produto):
    chave = produto.strip().lower()
    chave = re.sub(r"\s+", " ", chave)
    # aqui eu apenas formato a chave para evitar variações de espaço e caixa, como "  GC ", "Gas. Comum"
    # que aparecem nos arquivos de vendas. Assim para fazer uma busca padronizada.

    if chave not in MAPA_PRODUTOS:
        raise ValueError(f"Produto sem mapeamento: {produto}")

    return MAPA_PRODUTOS[chave]
    # retorno o equivalente da chave encontrada no dicionário de mapeamento.


def consolidar_vendas(pasta_entrada, precos):
    vendas_consolidadas = []
    arquivos_csv = sorted(pasta_entrada.glob("vendas_F*_marco2025.csv"))

    if not arquivos_csv:
        raise FileNotFoundError(f"Nenhum arquivo de vendas encontrado em {pasta_entrada}")

    for arquivo_csv in arquivos_csv:
        filial_id = identificar_filial(arquivo_csv.name)
        filial_nome = FILIAIS[filial_id]
        # padronizo o nome conforme o id encontrado no dicionário.

        with open(arquivo_csv, "r", encoding="utf-8-sig", newline="") as arquivo:
            leitor = csv.DictReader(arquivo)

            for linha in leitor:
                produto_canonico = normalizar_produto(linha["produto"])
                valor_total = float(linha["valor_total_brl"])
                preco_litro = precos[produto_canonico]["preco_medio_litro_brl"]
                volume = valor_total / preco_litro 

                vendas_consolidadas.append({
                    "data": linha["data"],
                    "filial_id": filial_id,
                    "filial_nome": filial_nome,
                    "produto_canonico": produto_canonico,
                    "valor_total_brl": f"{valor_total:.2f}",
                    "volume_estimado_litros": f"{volume:.2f}", 
                })

    return vendas_consolidadas
