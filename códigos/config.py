from pathlib import Path


# Caminho base do projeto, calculado a partir deste arquivo.
# Isso evita depender do usuario do Windows ou da pasta onde o script foi chamado.
BASE_DIR = Path(__file__).resolve().parent.parent

# Pastas onde estao os arquivos enviados pelas filiais.
PASTA_ENTRADA = BASE_DIR
PASTA_VENDAS = PASTA_ENTRADA / "vendas"
PASTA_EMAILS = PASTA_ENTRADA / "emails"

# Pasta onde os resultados do case serao salvos.
PASTA_RESULTADOS = PASTA_ENTRADA / "Resultados"


URL_PRECOS = "https://bridgenoc.github.io/case-postos/precos_marco2025.html"

# Modelo usado para resumir os e-mails pela API da Groq.
GROQ_MODEL = "llama-3.3-70b-versatile"

# Use True para ver o Chrome abrindo durante a automacao.
ABRIR_NAVEGADOR = True

# Tempo que o Chrome fica aberto apos carregar a tabela, quando ABRIR_NAVEGADOR=True.
TEMPO_VISUALIZACAO_NAVEGADOR = 3


FILIAIS = {
    "F001": "Posto Bandeirantes",
    "F002": "Auto Posto Central",
    "F003": "Posto São João",
    "F004": "Posto Ipiranga Express",
    "F005": "Posto Litoral Norte",
}


# Mapeamento das variacoes encontradas nos CSVs para os nomes padrao do case.
MAPA_PRODUTOS = {
    "gasolina comum": "Gasolina Comum",
    "gasolina comun": "Gasolina Comum",
    "gasolina c": "Gasolina Comum",
    "gas. comum": "Gasolina Comum",
    "gc": "Gasolina Comum",
    "etanol": "Etanol",
    "etanol hidratado": "Etanol",
    "etanol comum": "Etanol",
    "etanol hid.": "Etanol",
    "diesel s10": "Diesel S10",
    "diesel s-10": "Diesel S10",
    "diesel s10 aditivado": "Diesel S10",
    "dsl s10": "Diesel S10",
}
