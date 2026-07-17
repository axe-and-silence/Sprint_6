from selenium.webdriver.remote.webdriver import WebDriver
from .base_page import BasePage
from locators.order_pages_locators import OrderPageLocators
from locators.main_pages_locators import MainPageLocators

class OrderPage(BasePage):
    
    def __init__(self, driver: WebDriver):
        super().__init__(driver)
        self.go_to_page()
    
    # Функция клик на кнопку "Заказать" основной страницыclick_element
    def click_order_button_top(self):
        self.click_element(MainPageLocators.ORDER_BATTON_TOP) 

    # Функция ввода в поле "Имя" на странице "Для кого самокат"
    def enter_first_name(self, first_name):
        self.enter_text(OrderPageLocators.FIRST_NAME_FIELD, first_name)

    # Функция ввода в поле "Фамилия" на странице "Для кого самокат"
    def enter_second_name(self, second_name):
        self.enter_text(OrderPageLocators.SECOND_NAME_FIELD, second_name)

    # Функция ввода в поле "Адрес: куда привезти заказ" на странице "Для кого самокат"
    def enter_adress(self, adress):
        self.enter_text(OrderPageLocators.ADRESS_FIELD, adress)

    # Функция клик на строку "Станция метро" на странице "Для кого самокат"
    def click_subway_station(self):
        self.click_element(OrderPageLocators.SUBWAY_STATION_FIELD) 
    
    # Функция клик на строку "Комсомольская" в выпадающем списке "Станция метро" на странице "Для кого самокат"
    def click_komsomolskaya_station(self):
        self.click_element(OrderPageLocators.KOMSOMOLSKAYA_STATION)

    # Функция ввода в поле "Телефон: на него позвонит курьер" на странице "Для кого самокат"
    def enter_mobile_number(self, mobile_number):
        self.enter_text(OrderPageLocators.MOBILE_NUMBER_FIELD, mobile_number)
    
    # Функция клик на кнопку "Далее" на странице "Для кого самокат"
    def click_next_button(self):
        self.click_element(OrderPageLocators.NEXT_BUTTON)
    
    # Функция клик на Поле "Когда привезете самокат" на странице "Про аренду"
    def click_when_deliver_field(self):
        self.click_element(OrderPageLocators.WHEN_DELIVER_FIELD)
    
    # Функция клик на дату 22_07_26 в выпадающем календаре "Когда привезете самокат" на странице "Про аренду"
    def click_date_22_07_26(self):
        self.click_element(OrderPageLocators.DATE_22_07_26)

    # Функция клик на Поле "Срок арены" на странице "Про аренду"
    def click_date_23_07_26(self):
        self.click_element(OrderPageLocators.DATE_23_07_26)

    # Функция клик на поле "Срок арены" на странице "Про аренду"
    def click_rental_period_field(self):
        self.click_element(OrderPageLocators.RENTAL_PERIOD_FIELD)

    # Функция клик на "сутки" в выпадающем списке поля "Срок арены" на странице "Про аренду"
    def click_rental_period_1_day(self):
        self.click_element(OrderPageLocators.RENTAL_PERIOD_1_DAY)

        # Функция клик на "двое суток" в выпадающем списке поля "Срок арены" на странице "Про аренду"
    def click_rental_period_2_day(self):
        self.click_element(OrderPageLocators.RENTAL_PERIOD_2_DAY)
    
    # Функция клик на чек-бокс "черный жемчуг" в поле "Цвет самоката" на странице "Про аренду"
    def click_black_pearl_color(self):
        self.click_element(OrderPageLocators.BLACK_PEARL_COLOR)

    # Функция клик на чек-бокс "серая безысходность" в поле "Цвет самоката" на странице "Про аренду"
    def click_gray_despair_color(self):
        self.click_element(OrderPageLocators.GRAY_DESPAIR_COLOR)

    # Функция ввода в поле "Комментарий для курьера" на странице "Про аренду"
    def enter_courier_comment(self, courier_comment):
        self.enter_text(OrderPageLocators.COURIER_COMMENT, courier_comment)
    
    # Функция клик на кнопку принять куки "Да все привыкли" в поле "Цвет самоката" на странице "Про аренду"
    def click_cookie_button(self):
        self.click_element(OrderPageLocators.COOKIE_BUTTON)
    
    # Функция клик на кнопку "Заказать" на странице "Про аренду"
    def click_order_button(self):
        self.click_element(OrderPageLocators.ORDER_BUTTON)
    
    # Функция клик на кнопку "Да" на странице "Хотите оформить заказ?"
    def click_yes_button(self):
        self.click_element(OrderPageLocators.YES_BUTTON)
    
    # Функция клик на кнопку "Посмотреть статус" на странице "Про аренду"
    def click_viev_order_button(self):
        self.click_element(OrderPageLocators.VIEW_STATUS_BUTTON)
    
    # Функция клик на кнопку "Посмотреть статус" на странице "Про аренду"
    def click_logo_scooter(self):
        self.click_element(OrderPageLocators.LOGO_SCOOTER)
    
    def click_yandex_link(self):
        self.click_element(MainPageLocators.YANDEX_LINK)
    
    # Функция проверки окна "Заказ оформлен" 
    def check_order_placed_message(self):
        if self.ORDER_PLACED_MESSAGE:
            return True
    
    # Функция проверки возвращения на главную страницу 
    def check_website_slogan(self):
        if self.WEBSITE_SLOGAN:
            return True
    
    # Функция проверки перемещения на страницу Яндекса 
    def check_yandex_link(self):
        if self.EVERYTHING_CAN_BE_FOUND:
            return True

    # Функция создания заказа на аренду самоката с набором данных 1   
    def order_of_scooter_1(self,first_name,second_name,adress,mobile_number,courier_comment):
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

    # Функция создания заказа на аренду самоката с набором данных 2   
    def order_of_scooter_2(self,first_name,second_name,adress,mobile_number,courier_comment):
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

#    Функция создания заказа на аренду самоката с набором данных 2 + клик на логотип самоката
    def logo_scooter(self,first_name,second_name,adress,mobile_number,courier_comment):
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
    
    def yandex_link(self):
        self.click_yandex_link()



    







    