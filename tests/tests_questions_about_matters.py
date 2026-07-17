import pytest
from pages.main_pages import MainPage

# Проверка раскрывающиего текстового блока "Сколько это стоит?..." после прокрутки страницы вниз    
def test_how_much_block(setup_driver):  
        driver = setup_driver
        main_page = MainPage(driver)
        main_page.click_how_much_line()
        assert main_page.check_how_much_block

# Проверка раскрывающиего текстового блока "Хочу сразу несколько самокатов!..." после прокрутки страницы вниз     
def test_want_more_block(setup_driver):  
        driver = setup_driver
        main_page = MainPage(driver)
        main_page.click_want_more_line()
        assert main_page.check_want_more_block

# Проверка раскрывающиего текстового блока "Как рассчитывается время аренды?" после прокрутки страницы вниз     
def test_how_time_block(setup_driver):  
        driver = setup_driver
        main_page = MainPage(driver)
        main_page.click_how_time_line()
        assert main_page.check_how_time_block

# Проверка раскрывающиего текстового блока "Можно ли заказать самокат прямо на сегодня?" после прокрутки страницы вниз     
def test_can_i_now_block(setup_driver):  
        driver = setup_driver
        main_page = MainPage(driver)
        main_page.click_can_i_now_line()
        assert main_page.check_can_i_now_block

# Проверка раскрывающиего текстового блока "Можно ли продлить заказ или вернуть самокат раньше?" после прокрутки страницы вниз     
def test_will_you_be_extending_block(setup_driver):  
        driver = setup_driver
        main_page = MainPage(driver)
        main_page.click_can_i_extend_line()
        assert main_page.check_can_i_extend_block

# Проверка раскрывающиего текстового блока "Вы привозите зарядку вместе с самокатом?" после прокрутки страницы вниз     
def test_charging_block(setup_driver):  
        driver = setup_driver
        main_page = MainPage(driver)
        main_page.click_charging_with_scooter_line()
        assert main_page.check_charging_with_scooter_block

# Проверка раскрывающиего текстового блока "Можно ли отменить заказ?" после прокрутки страницы вниз     
def test_abord_block(setup_driver):  
        driver = setup_driver
        main_page = MainPage(driver)
        main_page.click_can_i_abord_line()
        assert main_page.check_can_i_abord_block

# Проверка раскрывающиего текстового блока "Я жизу за МКАДом, привезёте?" после прокрутки страницы вниз     
def test_zamkadish_block(setup_driver):  
        driver = setup_driver
        main_page = MainPage(driver)
        main_page.i_live_zamkad_line()
        assert main_page.check_i_live_zamkad_block