import time
from selenium.webdriver.common.by import By

def test_button_add_to_basket_is_present(browser):
    browser.get("http://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/")
    time.sleep(30)
    button = browser.find_element(By.CSS_SELECTOR, "button.btn-add-to-basket")

    assert button.is_displayed(), "Кнопка добавления в корзину не найдена!"