# Ideia

Projeto de automacao para consolidar vendas de filiais, coletar precos de referencia na web, resumir e-mails dos gerentes com IA e gerar os arquivos finais.

## Estrutura

- `códigos/main.py`: executa o fluxo completo.
- `códigos/navegador.py`: abre o Chrome com Selenium e coleta os precos da pagina web.
- `códigos/vendas.py`: le os CSVs, normaliza produtos e calcula volume estimado.
- `códigos/emails.py`: gera os resumos dos e-mails usando a API da Groq.
- `códigos/ranking.py`: monta rankings de faturamento.
- `códigos/CSV.py`: salva os arquivos `.csv`.
- `códigos/config.py`: guarda caminhos, URL, filiais, modelo de IA e mapeamento de produtos.

## Como rodar

No PowerShell, dentro da pasta do projeto:

```powershell
python códigos/main.py
```

Os arquivos de entrada sao lidos destas subpastas:

```text
Projeto\vendas
Projeto\emails
```

Os resultados sao salvos em:

```text
Projeto\Resultados
```

## Sobre a IA

O projeto usa a API da Groq para resumir os e-mails dos gerentes. A chave deve ficar em uma variavel de ambiente chamada `GROQ_API_KEY`, e nao escrita diretamente no codigo, porque ela funciona como uma senha de acesso.

O modelo padrao fica em `códigos/config.py`:

```python
GROQ_MODEL = "llama-3.3-70b-versatile"
```

Para configurar a chave somente na janela atual do PowerShell:

```powershell
$env:GROQ_API_KEY="cole_sua_chave_aqui"
python códigos/main.py
```

Para deixar a chave salva no seu usuario do Windows:

```powershell
[Environment]::SetEnvironmentVariable("GROQ_API_KEY", "cole_sua_chave_aqui", "User")
```

Depois de salvar, feche e abra o terminal novamente antes de rodar:

```powershell
python códigos/main.py
```

Caso a variavel nao esteja configurada ou a API retorne erro, o projeto ainda roda, mas o CSV de resumos dos e-mails sera preenchido com uma mensagem de alerta para revisao.

## Navegador

Por padrao, o Chrome abre durante a automacao para mostrar a pagina de precos sendo acessada. Esse comportamento fica no arquivo `códigos/config.py`:

```python
ABRIR_NAVEGADOR = True
TEMPO_VISUALIZACAO_NAVEGADOR = 3
```

Se quiser rodar sem abrir janela, altere `ABRIR_NAVEGADOR` para `False`.
