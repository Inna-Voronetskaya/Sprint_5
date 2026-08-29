from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import Locators
from constants import BASE_URL


class TestConstructor:
    """Тесты конструктора"""
    
    def test_switch_to_buns_tab(self, driver):
        driver.get(BASE_URL)
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located(Locators.MAIN_PAGE_HEADER)
        )
        element = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(Locators.BUNS_TAB)
        )
        driver.execute_script("arguments[0].click();", element)
        
        active_tab = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(Locators.ACTIVE_TAB)
        )
        assert active_tab.text == "Булки"
    
    def test_switch_to_sauces_tab(self, driver):
        driver.get(BASE_URL)
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located(Locators.MAIN_PAGE_HEADER)
        )
        element = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(Locators.SAUCES_TAB)
        )
        driver.execute_script("arguments[0].click();", element)
        
        active_tab = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(Locators.ACTIVE_TAB)
        )
        assert active_tab.text == "Соусы"
    
    def test_switch_to_fillings_tab(self, driver):
        driver.get(BASE_URL)
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located(Locators.MAIN_PAGE_HEADER)
        )
        element = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(Locators.FILLINGS_TAB)
        )
        driver.execute_script("arguments[0].click();", element)
        
        active_tab = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(Locators.ACTIVE_TAB)
        )
        assert active_tab.text == "Начинки"