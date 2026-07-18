from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.common.exceptions import ElementClickInterceptedException, TimeoutException
from constants import Constants

class BasePage:
    def __init__(self, driver: WebDriver):
        self.driver = driver
    
    def go_to_page(self):
        self.driver.get(Constants.base_url)
    
    def find_element(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            EC.presence_of_element_located(locator)
        )
    
    def click_element(self, locator, timeout=10):
                return WebDriverWait(self.driver, timeout).until(
            EC.element_to_be_clickable (locator)
        ).click()
    

    def enter_text(self, locator, text, timeout=10):
        element = WebDriverWait(self.driver, timeout).until(EC.presence_of_element_located(locator))
        element.clear()
        element.send_keys(text)
    
    def wait_for_element_present(self, locator, timeout=10):
        """Ожидание появления элемента в DOM"""
        return WebDriverWait(self.driver, timeout).until(
            EC.presence_of_element_located(locator)
        )
    
    def wait_for_element_visible(self, locator, timeout=10):
        """Ожидание видимости элемента"""
        return WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located(locator)
        )
    
    def wait_for_element_clickable(self, locator, timeout=10):
        """Ожидание кликабельности элемента"""
        return WebDriverWait(self.driver, timeout).until(
            EC.element_to_be_clickable(locator)
        )
    
    def scroll_to_root(self):
        """Скролл к элементу root"""
        try:
            root_element = self.driver.find_element(By.ID, "root")
            self.driver.execute_script("arguments[0].scrollIntoView();", root_element)
        except:
            pass
    
    def scroll_to_element(self, element):
        """Плавный скролл к элементу с центрированием"""
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});",
            element
        )
    
    def click_via_js(self, element):
        """Клик через JavaScript"""
        self.driver.execute_script("arguments[0].click();", element)
    
    def click_element_withscroll(self, locator, timeout=10):
        """Клик по элементу с предварительным скроллом"""
        
        self.scroll_to_root()
        
        
        element = self.wait_for_element_present(locator, timeout)
        
        
        self.scroll_to_element(element)
        
        
        try:
            self.wait_for_element_clickable(locator, timeout).click()
        except ElementClickInterceptedException:
            self.click_via_js(element)
    
    def is_element_displayed(self, locator, timeout=5):
        """Проверка видимости элемента"""
        try:
            self.wait_for_element_visible(locator, timeout)
            return True
        except TimeoutException:
            return False