from selenium import webdriver
from selenium.webdriver.chrome.options import Options

def get_local_driver():
    options = Options()
    options.add_argument("--headless")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--lang=es")
    return webdriver.Chrome(options=options)