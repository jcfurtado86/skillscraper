from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import json

def configurar_driver(url):
  driver = webdriver.Chrome()
  driver.get(url)

  WebDriverWait(driver, 10).until(
    lambda d: d.execute_script("return document.readyState") == "complete"
  )

  return driver

def procurar_vagas(driver):
  driver.find_element(By.ID, "didomi-notice-agree-button").click()
  cargo = driver.find_element(By.ID, "keywordsCombo")

  cargo.clear()
  cargo.send_keys("TI")
  cargo.send_keys(Keys.RETURN)

def extrair_vagas(driver, limite=2):
  guia_primeira = driver.window_handles[0]
  vagas = driver.find_elements(By.CSS_SELECTOR, "div.d-flex.gap-8.justify-content-between > a")
  dados_extraidos = []
  contador = 0

  for vaga in vagas:
    if contador >= limite:
      break

    link = vaga.get_attribute("href")

    driver.execute_script(f"window.open('{link}')")
    guia_segunda = driver.window_handles[1]
    driver.switch_to.window(guia_segunda)

    vaga_nome = driver.find_element(By.CLASS_NAME, "js_vacancyHeaderTitle").text
    vaga_empresa = driver.find_element(By.CSS_SELECTOR, "div.d-flex.justify-content-between.text-break.mb-16 > div:nth-child(1) > div.d-flex.mb-4.align-items-baseline > div.h4 > a").get_attribute("title")
    vaga_empresa = vaga_empresa.removesuffix(" Trabalhe Conosco").strip()
    vaga_local = driver.find_element(By.CSS_SELECTOR, "div.d-flex.justify-content-between.text-break.mb-16 > div:nth-child(1) > div:nth-child(3) > div:nth-child(1)").text
    vaga_descricao = driver.find_element(By.CSS_SELECTOR, "div > form > div.pt-24.text-medium.js_vacancyDataPanels.js_applyVacancyHidden > p.mb-16.text-break.white-space-pre-line").text
    vaga_data = driver.find_element(By.CSS_SELECTOR, "div.d-flex.justify-content-between.text-break.mb-16 > div.ml-16.js_applyVacancyHidden.js_visibleWhileKillers > div").text
    vaga_modelo_de_trabalho = driver.find_element(By.CSS_SELECTOR, "div.d-flex.justify-content-between.text-break.mb-16 > div:nth-child(1) > div:nth-child(3) > div.text-medium.small.font-weight-bold.mb-4").text

    try:
      vaga_exigencia = driver.find_element(By.CSS_SELECTOR, "div > form > div.pt-24.text-medium.js_vacancyDataPanels.js_applyVacancyHidden > div:nth-child(7) > ul")
      vaga_exigencia = [li.text for li in vaga_exigencia.find_elements(By.TAG_NAME, "li")]
    except:
      vaga_exigencia = []
    
    try:
      vaga_valorizado = driver.find_element(By.CSS_SELECTOR, "div > form > div.pt-24.text-medium.js_vacancyDataPanels.js_applyVacancyHidden > div:nth-child(9) > ul")
      vaga_valorizado = [li.text for li in vaga_valorizado.find_elements(By.TAG_NAME, "li")]
    except:
      vaga_valorizado = []

    try:
      vaga_habilidade = driver.find_elements(By.CLASS_NAME, "tag-outline-primary")
      vaga_habilidade = [i.text for i in vaga_habilidade]
    except:
      vaga_habilidade = []

    dados = {
      "nome": vaga_nome,
      "empresa": vaga_empresa,
      "local": vaga_local,
      "descricao": vaga_descricao,
      "data": vaga_data,
      "modelo_de_trabalho": vaga_modelo_de_trabalho,
      "exigencia": vaga_exigencia,
      "valorizado": vaga_valorizado,
      "habilidade": vaga_habilidade
    }

    dados_extraidos.append(dados)

    driver.close()
    driver.switch_to.window(guia_primeira)
    contador += 1

  return dados_extraidos

def salvar_em_json(dados):
  with open("vagas.json", "w", encoding="utf-8") as f:
    json.dump(dados, f, ensure_ascii=False, indent=4)

def main():
  url = "https://www.infojobs.com.br/empregos.aspx?palabra=TI"
  driver = configurar_driver(url)

  try:
    procurar_vagas(driver)
    vagas = extrair_vagas(driver, limite=20)
    salvar_em_json(vagas)
    print(f"[OK] {len(vagas)} vagas salvas em 'vagas.json'")
  finally:
    driver.quit()
    print("[OK] Driver encerrado.")

if __name__ == "__main__":
  main()