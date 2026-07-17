import pytest
from pages.main_pages import MainPage

# Проверка раскрывающиего текстового блока "Сколько это стоит?..." после прокрутки страницы вниз    
def test_how_much_block(setup_driver):  
        driver = setup_driver
        main_page = MainPage(driver)
        main_page.click_how_much_line()
        assert main_page.check_how_much_block