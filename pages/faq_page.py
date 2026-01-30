import allure

from pages.base_page import BasePage
from locators.faq_page_locators import FaqLocators


class FaqPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)

    @allure.step('Нажать на вопрос: "Сколько это стоит? И как оплатить"')
    def click_price_question(self):
        self.click_with_scroll(FaqLocators.PRICE_QUESTION)
    
    @allure.step('Ответ на вопрос: "Сколько это стоит? И как оплатить"')
    def get_price_answer(self):
        return self.get_text_from_element(FaqLocators.PRICE_ANSWER)
    
    @allure.step('Нажать на вопрос: "Хочу сразу несколько самокатов! Так можно?"')
    def click_order_few_question(self):
        self.click_with_scroll(FaqLocators.ORDER_FEW_QUESTION)

    @allure.step('Ответ на вопрос: "Хочу сразу несколько самокатов! Так можно"')
    def get_order_few_answer(self):
        return self.get_text_from_element(FaqLocators.ORDER_FEW_ANSWER)
    
    @allure.step('Нажать на вопрос: "Как рассчитывается время аренды?"')
    def click_time_rent_question(self):
        self.click_with_scroll(FaqLocators.TIME_RENT_QUESTION)

    @allure.step('Ответ на вопрос: "Как рассчитывается время аренды?"')
    def get_time_rent_answer(self):
        return self.get_text_from_element(FaqLocators.TIME_RENT_ANSWER)

    @allure.step('Нажать на вопрос: "Можно ли заказать самокат прямо на сегодня?"')
    def click_order_today_question(self):
        self.click_with_scroll(FaqLocators.ORDER_TODAY_QUESTION)

    @allure.step('Ответ на вопрос: "Можно ли заказать самокат прямо на сегодня?"')
    def get_order_today_answer(self):
        return self.get_text_from_element(FaqLocators.ORDER_TODAY_ANSWER)

    @allure.step('Нажать на вопрос: "Можно ли продлить заказ или вернуть самокат раньше?"')
    def click_extend_or_return_question(self):
        self.click_with_scroll(FaqLocators.EXTEND_OR_RETURN_QUESTION)

    @allure.step('Ответ на вопрос: "Можно ли продлить заказ или вернуть самокат раньше?"')
    def get_extend_or_return_answer(self):
        return self.get_text_from_element(FaqLocators.EXTEND_OR_RETURN_ANSWER)

    @allure.step('Нажать на вопрос: "Вы привозите зарядку вместе с самокатом?"')
    def click_scooter_charger_question(self):
        self.click_with_scroll(FaqLocators.SCOOTER_CHARGER_QUESTION)

    @allure.step('Ответ на вопрос: "Вы привозите зарядку вместе с самокатом?"')
    def get_scooter_charger_answer(self):
        return self.get_text_from_element(FaqLocators.SCOOTER_CHARGER_ANSWER)

    @allure.step('Нажать на вопрос: "Можно ли отменить заказ?"')
    def click_cancel_order_question(self):
        self.click_with_scroll(FaqLocators.CANCEL_ORDER_QUESTION)

    @allure.step('Ответ на вопрос: "Можно ли отменить заказ?"')
    def get_cancel_order_answer(self):
        return self.get_text_from_element(FaqLocators.CANCEL_ORDER_ANSWER)

    @allure.step('Нажать на вопрос: "Я жизу за МКАДом, привезёте?"')
    def click_outside_mkad_question(self):
        self.click_with_scroll(FaqLocators.OUTSIDE_MKAD_QUESTION)

    @allure.step('Ответ на вопрос: "Я жизу за МКАДом, привезёте?"')
    def get_outside_mkad_answer(self):
        return self.get_text_from_element(FaqLocators.OUTSIDE_MKAD_ANSWER)