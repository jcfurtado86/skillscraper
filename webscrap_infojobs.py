from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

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
  cargo.send_keys("Analista de tecnologia da informação")
  cargo.send_keys(Keys.RETURN)

def extrair_vagas(driver):
  vagas = driver.find_elements(By.CLASS_NAME, "js_vacancyHeaderTitle")

def main():
  url = "https://www.infojobs.com.br/empregos.aspx"
  driver = configurar_driver(url)

  try:
    procurar_vagas(driver)
    extrair_vagas(driver)
    time.sleep(3)
  finally:
    driver.quit()
    print("[OK] Driver encerrado.")

if __name__ == "__main__":
  main()