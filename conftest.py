import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options

@pytest.fixture()
def driver():
    options = Options()
    service = Service()
    driver = webdriver.Chrome(service=service, options=options)
    yield driver
    driver.quit()