import csv


def salvar_em_csv(dados, cabecalho, nome_arquivo):
    if not dados:
        print("Nenhum dado para salvar.")
        return

    with open(nome_arquivo, "w", encoding="utf-8-sig", newline="") as arquivo:
        escritor = csv.DictWriter(arquivo, fieldnames=cabecalho)
        escritor.writeheader()
        escritor.writerows(dados)

    print(f"Arquivo CSV salvo como {nome_arquivo}")
