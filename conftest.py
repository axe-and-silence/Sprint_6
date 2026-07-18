from selenium import webdriver
import pytest

# Фикстура на инициализацию драйвера
@pytest.fixture(scope='session')
def setup_driver():
    # Фаза настройки: инициализируем драйвер
    setup_driver = webdriver.Firefox()
    
    # Здесь мы «возвращаем» драйвер тесту — точка yield
    yield setup_driver
    
    # Фаза очистки: закрываем драйвер после теста
    setup_driver.quit()