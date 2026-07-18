import allure
from selenium.webdriver.remote.webdriver import WebDriver
from .base_page import BasePage
from locators.order_pages_locators import OrderPageLocators
from locators.main_pages_locators import MainPageLocators

class OrderPage(BasePage):
    
    def __init__(self, driver: WebDriver):
        super().__init__(driver)
        self.go_to_page()
    
    @allure.step('Кликнуть на кнопку "Заказать" на главной странице в верхнем правом углу')
    def click_order_button_top(self):
        self.click_element(MainPageLocators.ORDER_BATTON_TOP)
    
    @allure.step('Ввести имя взятое из набора данных')
    def enter_first_name(self, first_name):
        self.enter_text(OrderPageLocators.FIRST_NAME_FIELD, first_name)
    
    @allure.step('Ввести фамилию взятую из набора данных')
    def enter_second_name(self, second_name):
        self.enter_text(OrderPageLocators.SECOND_NAME_FIELD, second_name)
    
    @allure.step('Ввести адрес взятый из набора данных')
    def enter_adress(self, adress):
        self.enter_text(OrderPageLocators.ADRESS_FIELD, adress)
    
    @allure.step('Кликнуть на поле "Станция метро"')
    def click_subway_station(self):
        self.click_element(OrderPageLocators.SUBWAY_STATION_FIELD)
    
    @allure.step('Выбрать станцию "Комсомольская"')
    def click_komsomolskaya_station(self):
        self.click_element(OrderPageLocators.KOMSOMOLSKAYA_STATION)
    
    @allure.step('Ввести номер телефона взятый из набора данных')
    def enter_mobile_number(self, mobile_number):
        self.enter_text(OrderPageLocators.MOBILE_NUMBER_FIELD, mobile_number)
    
    @allure.step('Кликнуть на кнопку "Далее"')
    def click_next_button(self):
        self.click_element(OrderPageLocators.NEXT_BUTTON)
    
    @allure.step('Кликнуть на поле "Когда привезти самокат"')
    def click_when_deliver_field(self):
        self.click_element(OrderPageLocators.WHEN_DELIVER_FIELD)
    
    @allure.step('Выбрать дату 22.07.26 из формы календаря поля "Когда привезти самокат"')
    def click_date_22_07_26(self):
        self.click_element(OrderPageLocators.DATE_22_07_26)
    
    @allure.step('Выбрать дату 23.07.26 из формы календаря поля "Когда привезти самокат"')
    def click_date_23_07_26(self):
        self.click_element(OrderPageLocators.DATE_23_07_26)
    
    @allure.step('Кликнуть на поле "Срок аренды"')
    def click_rental_period_field(self):
        self.click_element(OrderPageLocators.RENTAL_PERIOD_FIELD)
    
    @allure.step('Выбрать срок аренды: сутки')
    def click_rental_period_1_day(self):
        self.click_element(OrderPageLocators.RENTAL_PERIOD_1_DAY)
    
    @allure.step('Выбрать срок аренды: двое суток')
    def click_rental_period_2_day(self):
        self.click_element(OrderPageLocators.RENTAL_PERIOD_2_DAY)
    
    @allure.step('Выбрать цвет самоката: черный жемчуг')
    def click_black_pearl_color(self):
        self.click_element(OrderPageLocators.BLACK_PEARL_COLOR)
    
    @allure.step('Выбрать цвет самоката: серая безысходность')
    def click_gray_despair_color(self):
        self.click_element(OrderPageLocators.GRAY_DESPAIR_COLOR)
    
    @allure.step('Ввести комментарий для курьера взятый из набора данных')
    def enter_courier_comment(self, courier_comment):
        self.enter_text(OrderPageLocators.COURIER_COMMENT, courier_comment)
    
    @allure.step('Кликнуть на кнопку принятия куки')
    def click_cookie_button(self):
        self.click_element(OrderPageLocators.COOKIE_BUTTON)
    
    @allure.step('Кликнуть на кнопку "Заказать"')
    def click_order_button(self):
        self.click_element(OrderPageLocators.ORDER_BUTTON)
    
    @allure.step('Подтвердить заказ — кликнуть "Да"')
    def click_yes_button(self):
        self.click_element(OrderPageLocators.YES_BUTTON)
    
    @allure.step('Кликнуть на кнопку "Посмотреть статус"')
    def click_viev_order_button(self):
        self.click_element(OrderPageLocators.VIEW_STATUS_BUTTON)
    
    @allure.step('Кликнуть на логотип "Самокат"')
    def click_logo_scooter(self):
        self.click_element(OrderPageLocators.LOGO_SCOOTER)
    
    @allure.step('Кликнуть на ссылку "Яндекс"')
    def click_yandex_link(self):
        self.click_element(MainPageLocators.YANDEX_LINK)
    
    @allure.step('Проверить, что отображается сообщение "Заказ оформлен"')
    def check_order_placed_message(self):
        return self.is_element_displayed(OrderPageLocators.ORDER_PLACED_MESSAGE)
    
    @allure.step('Проверить, что отображается слоган сайта')
    def check_website_slogan(self):
        return self.is_element_displayed(OrderPageLocators.LOGO_SCOOTER)
    
    @allure.step('Проверить, что отображается страница Яндекса')
    def check_yandex_link(self):
        return self.is_element_displayed(OrderPageLocators.EVERYTHING_CAN_BE_FOUND)
    
    @allure.step('Оформить заказ самоката (набор данных 1)')
    def order_of_scooter_1(self, first_name, second_name, adress, mobile_number, courier_comment):
        self.click_order_button_top()
        self.enter_first_name(first_name)
        self.enter_second_name(second_name)
        self.enter_adress(adress)
        self.click_subway_station()
        self.click_komsomolskaya_station()
        self.enter_mobile_number(mobile_number)
        self.click_next_button()
        self.click_when_deliver_field()
        self.click_date_22_07_26()
        self.click_rental_period_field()
        self.click_rental_period_1_day()
        self.click_black_pearl_color()
        self.enter_courier_comment(courier_comment)
        self.click_cookie_button()
        self.click_order_button()
        self.click_yes_button()
    
    @allure.step('Оформить заказ самоката (набор данных 2)')
    def order_of_scooter_2(self, first_name, second_name, adress, mobile_number, courier_comment):
        self.click_order_button_top()
        self.enter_first_name(first_name)
        self.enter_second_name(second_name)
        self.enter_adress(adress)
        self.click_subway_station()
        self.click_komsomolskaya_station()
        self.enter_mobile_number(mobile_number)
        self.click_next_button()
        self.click_when_deliver_field()
        self.click_date_23_07_26()
        self.click_rental_period_field()
        self.click_rental_period_2_day()
        self.click_gray_despair_color()
        self.enter_courier_comment(courier_comment)
        self.click_order_button()
        self.click_yes_button()
    
    @allure.step('Оформить заказ и кликнуть на логотип "Самокат"')
    def logo_scooter(self, first_name, second_name, adress, mobile_number, courier_comment):
        self.click_order_button_top()
        self.enter_first_name(first_name)
        self.enter_second_name(second_name)
        self.enter_adress(adress)
        self.click_subway_station()
        self.click_komsomolskaya_station()
        self.enter_mobile_number(mobile_number)
        self.click_next_button()
        self.click_when_deliver_field()
        self.click_date_23_07_26()
        self.click_rental_period_field()
        self.click_rental_period_2_day()
        self.click_gray_despair_color()
        self.enter_courier_comment(courier_comment)
        self.click_order_button()
        self.click_yes_button()
        self.click_viev_order_button()
        self.click_logo_scooter()
    
    @allure.step('Кликнуть на ссылку "Яндекс"')
    def yandex_link(self):
        self.click_yandex_link()



    







    