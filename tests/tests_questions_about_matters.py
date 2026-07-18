import pytest
from pages.main_pages import MainPage
from faq_data import FAQ_LIST, FAQ_IDS


class TestsQuestionsAboutMatters:
    
    @pytest.mark.parametrize(
        "question_text, question_locator, answer_locator",
        FAQ_LIST,
        ids=FAQ_IDS
    )
    def test_faq_blocks(self, setup_driver, question_text, question_locator, answer_locator):
        """Проверка раскрытия текстового блока с ответом после клика по вопросу"""
        driver = setup_driver
        main_page = MainPage(driver)
        
        # Кликаем по вопросу (со скроллом) и ждём ответ
        main_page.click_question(question_locator, answer_locator)
        
        # Проверяем, что ответ отобразился
        assert main_page.check_answer_displayed(answer_locator), \
            f"Ответ на вопрос '{question_text}' не отобразился"