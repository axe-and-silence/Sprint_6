import pytest
from pages.order_pages import OrderPage
from constants import Constants

# Проверка процесса заказа самоката с набором данных 1   
class Tests_Order_Of_Scooter:

        def tests_order_of_scooter_1(self, setup_driver):  
                driver = setup_driver
                order_page = OrderPage(driver)
                order_page.order_of_scooter_1(Constants.first_name_1,Constants.second_name_1,Constants.adress_1,Constants.mobile_number_1,Constants.courier_comment_1)
        
                assert order_page.check_order_placed_message
                assert order_page.check_website_slogan
                assert order_page.check_yandex_link

# Проверка процесса заказа самоката с набором данных 2   
        def tests_order_of_scooter_2(self, setup_driver):  
                driver = setup_driver
                order_page = OrderPage(driver)
                order_page.order_of_scooter_2(Constants.first_name_2,Constants.second_name_2,Constants.adress_2,Constants.mobile_number_2,Constants.courier_comment_2)
        
                assert order_page.check_order_placed_message
                assert order_page.check_website_slogan
                assert order_page.check_yandex_link
