import json
import os
import time

import requests

from config import FILIAIS, GROQ_MODEL
from vendas import identificar_filial


def montar_prompt(texto_email, filial_id, filial_nome):
    # O prompt limita a resposta a JSON para facilitar a gravacao direta no CSV final.
    return f"""
Analise o e-mail abaixo, enviado pelo gerente da filial {filial_id} - {filial_nome}.
Responda somente com JSON valido, sem markdown, com as chaves:
resumo: string com 2 a 3 frases;
destaques: lista com ate 3 pontos relevantes;
alertas: lista de problemas ou ocorrencias que merecem atencao da sede, podendo ser vazia;
sentimento_geral: positivo, neutro ou negativo.

E-mail:
{texto_email}
""".strip()


def chamar_groq(prompt):
    # A chave fica fora do codigo para evitar expor credenciais no projeto.
    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise RuntimeError("GROQ_API_KEY nao configurada.")

    url = "https://api.groq.com/openai/v1/chat/completions"

    dados = {
        "model": GROQ_MODEL,
        "messages": [
            {
                "role": "user",
                "content": prompt,
            }
        ],
        "temperature": 0.2,
        "response_format": {
            "type": "json_object",
        },
    }
    # aqui eu configuro a chamada para a API da Groq, usando o modelo definido no config.py e passando o prompt como
    # mensagem do usuário. A temperatura baixa é para tentar garantir respostas mais objetivas e consistentes,
    # e o response_format é para indicar que espero um JSON de volta, o que ajuda a evitar respostas em texto livre.

    resposta = requests.post(
        url,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "User-Agent": "Mozilla/5.0",
        },
        json=dados,
        timeout=30,
    )
    # aqui simplesmente envio a requisição POST para a API da Groq, passando os dados no formato JSON
    # e incluindo a chave de autenticação no header.

    if resposta.status_code != 200:
        raise RuntimeError(
            f"Groq retornou erro {resposta.status_code}: {resposta.text}"
        )

    retorno = resposta.json()

    # A API segue o formato de chat completions: o texto final vem na primeira choice.
    texto = retorno["choices"][0]["message"]["content"]

    return json.loads(limpar_json_resposta(texto))


def limpar_json_resposta(texto):
    # Mantida como protecao caso algum modelo devolva o JSON dentro de bloco markdown.
    texto = texto.strip()

    if texto.startswith("```json"):
        texto = texto.removeprefix("```json").strip()
    elif texto.startswith("```"):
        texto = texto.removeprefix("```").strip()

    if texto.endswith("```"):
        texto = texto.removesuffix("```").strip()

    return texto


def resumir_emails(pasta_entrada):
    linhas = []
    arquivos_txt = sorted(pasta_entrada.glob("email_F*_marco2025.txt"))

    if not arquivos_txt:
        raise FileNotFoundError(f"Nenhum arquivo de e-mail encontrado em {pasta_entrada}")

    for arquivo_txt in arquivos_txt:
        filial_id = identificar_filial(arquivo_txt.name)
        filial_nome = FILIAIS[filial_id]

        with open(arquivo_txt, "r", encoding="utf-8") as arquivo:
            texto_email = arquivo.read()

        prompt = montar_prompt(texto_email, filial_id, filial_nome)

        try:
            resultado = chamar_groq(prompt)
            time.sleep(20)
        except Exception as erro:
            resultado = {
                "resumo": "Resumo nao disponivel devido a erro na chamada da API.",
                "alertas": [f"Verificar configuracao da Groq: {erro}"],
                "sentimento_geral": "neutro",
            }

        linhas.append({
            "filial_id": filial_id,
            "filial_nome": filial_nome,
            "resumo": resultado.get("resumo", ""),
            "alertas": "; ".join(resultado.get("alertas", [])),
            "sentimento_geral": resultado.get("sentimento_geral", "neutro"),
        })

    return linhas
