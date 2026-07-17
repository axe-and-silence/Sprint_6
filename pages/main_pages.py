from selenium.webdriver.remote.webdriver import WebDriver
from .base_page import BasePage
from locators.main_pages_locators import MainPageLocators

class MainPage(BasePage):
    
    def __init__(self, driver: WebDriver):
        super().__init__(driver)
        self.go_to_page()
 

    def click_how_much_line(self):
        self.click_element_withscroll(MainPageLocators.HOW_MUCH_LINE)    

    def click_want_more_line(self):
        self.click_element_withscroll(MainPageLocators.WANT_MORE_LINE)
    
    def click_how_time_line(self):
        self.click_element_withscroll(MainPageLocators.HOW_TIME_LINE)

    def click_can_i_now_line(self):
        self.click_element_withscroll(MainPageLocators.CAN_I_NOW_LINE)

    def click_can_i_extend_line(self):
        self.click_element_withscroll(MainPageLocators.CAN_I_EXTEND_LINE)

    def click_charging_with_scooter_line(self):
        self.click_element_withscroll(MainPageLocators.CHARGING_WITH_SCOOTER_LINE)

    def click_can_i_abord_line(self):
        self.click_element_withscroll(MainPageLocators.CAN_I_ABORD_LINE)
    
    def i_live_zamkad_line(self):
        self.click_element_withscroll(MainPageLocators.I_LIVE_ZAMKAD_LINE)
    
    def check_how_much_block(self):
        if self.how_much_block:
            return True

    def check_want_more_block(self):
        if self.want_more_block:
            return True
        
    def check_how_time_block(self):
        if self.how_time_block:
            return True
    
    def check_can_i_now_block(self):
        if self.can_i_now_block:
            return True
    
    def check_can_i_extend_block(self):
        if self.can_i_extend_block:
            return True
        
    def check_charging_with_scooter_block(self):
        if self.charging_with_scooter_block:
            return True
    
    def check_can_i_abord_block(self):
        if self.can_i_abord_block:
            return True

    def check_i_live_zamkad_block(self):
        if self.i_live_zamkad_block:
            return True

