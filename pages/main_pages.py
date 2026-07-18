import allure
from selenium.webdriver.remote.webdriver import WebDriver
from .base_page import BasePage
from locators.main_pages_locators import MainPageLocators

class MainPage(BasePage):
    
    def __init__(self, driver: WebDriver):
        super().__init__(driver)
        self.go_to_page()
 

    @allure.step('Кликнуть по вопросу и дождаться раскрытия ответа')
    def click_question(self, question_locator, answer_locator, timeout=10):
        """Скроллит к вопросу, кликает и ждёт раскрытия ответа"""
        self.click_element_withscroll(question_locator, timeout)
        self.wait_for_element_visible(answer_locator, timeout)
    
    @allure.step('Проверить, что ответ отображается')
    def check_answer_displayed(self, answer_locator):
        """Проверяет, что ответ отображается"""
        return self.is_element_displayed(answer_locator)
