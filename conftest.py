import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options

def pytest_addoption(parser):
    parser.addoption('--language', action='store', default='en',
                     help="Choose language for browser")
@pytest.fixture
def browser(request):
    lang = request.config.getoption("--language")

    options = Options()
    options.add_argument(f"--lang={lang}")

    driver = webdriver.Chrome(service = Service('../chromedriver.exe'), options = options)

    yield driver

    driver.quit()