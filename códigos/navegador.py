from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


# Abre o navegador Chrome usando Selenium.
def iniciar_navegador(headless=False):
    options = Options()

    if headless:
        options.add_argument("--headless=new")

    options.add_argument("--window-size=1920,1080")
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")

    service = Service()
    driver = webdriver.Chrome(service=service, options=options)
    return driver


# Acessa a pagina do case e extrai a tabela de precos medios.
def coletar_precos(driver, url):
    driver.get(url)


    tabela = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, "table#precos tbody"))
    )

    linhas = tabela.find_elements(By.TAG_NAME, "tr")
    precos = {}

    for linha in linhas:
        colunas = linha.find_elements(By.TAG_NAME, "td")

        produto = colunas[0].text.strip()
        preco = float(colunas[1].text.strip().replace(",", "."))
        unidade = colunas[2].text.strip()

        precos[produto] = {
            "produto": produto,
            "preco_medio_litro_brl": preco,
            "unidade": unidade,
        }

    return precos