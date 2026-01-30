import allure
from selenium.webdriver.support import expected_conditions as EC


from pages.base_page import BasePage
from locators.order_page_locators import (
    OrderButtonLocators,
    OrderFormLocators,
    AboutOrderLocators,
    OrderLogoPage
)


class OrderPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        
    @allure.step('Нажатие на верхнюю кнопку заказать')
    def click_on_header_order_button(self):
        self.click_with_scroll(OrderButtonLocators.HEADER_ORDER_BUTTON)
    
    @allure.step('Нажатие на нижнюю кнопку заказать')
    def click_on_bottom_order_button(self):
        self.click_with_scroll(OrderButtonLocators.BOTTOM_ORDER_BUTTON)
    
    @allure.step('Выбрать станцию метро')
    def select_subway_station(self, station):
        subway_element = self.wait_for_element_clickable(OrderFormLocators.SUBWAY_STATION)
        subway_element.click()
        subway_element.send_keys(station)
        self.wait_for_element_clickable(OrderFormLocators.SUBWAY_STATION_DROPDOWN).click()

    @allure.step('Заполнить форму заказа: "Для кого самокат"')
    def order_form(self, name, last_name, address, station, phone):
        self.wait_for_element_visible(OrderFormLocators.ORDER_TITLE)
        self.enter_text(OrderFormLocators.NAME, name)
        self.enter_text(OrderFormLocators.LAST_NAME, last_name)
        self.enter_text(OrderFormLocators.ADDRESS, address)
        self.select_subway_station(station)
        self.enter_text(OrderFormLocators.PHONE, phone)
        self.click_with_scroll(OrderFormLocators.NEXT_BUTTON)

    @allure.step('Выбрать дату достаки')
    def select_order_date(self):
        self.wait_for_element_clickable(AboutOrderLocators.ORDER_DATE)
        self.click_with_scroll(AboutOrderLocators.ORDER_DATE)
        self.click_with_scroll(AboutOrderLocators.ORDER_DATE_CHOOSE_DAY)

    @allure.step('Выбрать период аренды')
    def select_scooter_period(self, period):
        control = self.wait_for_element_visible(AboutOrderLocators.RENT_PERIOD)
        self.scroll_to_element(control)
        self.driver.execute_script('window.scrollBy(0, -200);')
        self.action_click(control)
        self.wait_for_element_visible(AboutOrderLocators.RENT_PERIOD_MENU)
        period_locator = {
            'сутки': AboutOrderLocators.RENT_PERIOD_ONE_DAY,
            'семеро суток': AboutOrderLocators.RENT_PERIOD_SEVEN_DAYS
        }
        option = self.wait_for_element_visible(period_locator[period])
        self.scroll_to_element(option)
        self.action_click(option)

    @allure.step('Выбрать цвет самоката')
    def select_scooter_color(self, color):
        self.wait_for_element_clickable(AboutOrderLocators.SCOOTER_COLOR_GREY)
        color_locator = {
            'black': AboutOrderLocators.SCOOTER_COLOR_BLACK,
            'grey': AboutOrderLocators.SCOOTER_COLOR_GREY
        }
        locator = color_locator[color]
        self.click_with_scroll(locator)
    
    @allure.step('Заполнить форму заказа: "Про аренду"')
    def about_order_form(self, period, color, comment):
        self.wait_for_element_visible(AboutOrderLocators.ABOUT_ORDER_TITLE)
        self.select_order_date()
        self.select_scooter_period(period)
        self.select_scooter_color(color)
        self.enter_text(AboutOrderLocators.COMMENT, comment)
        self.click_with_scroll(AboutOrderLocators.ORDER_BUTTON)
        self.click_with_scroll(AboutOrderLocators.YES_BUTTON)

    @allure.step('Получение информации о успешном заказе')
    def get_success_status(self):
        element = self.wait_for_element_visible(AboutOrderLocators.SUCCESS_ORDER)
        return element.text

    @allure.step('Нажатие на логотип Яндекса')
    def click_on_ya_logo(self):
        self.click_with_scroll(OrderLogoPage.YANDEX_LOGO)
        self.switch_to_new_window()

    @allure.step('Нажатие на логотип "Самокат"')
    def click_on_scooter_logo(self):
        self.click_with_scroll(OrderLogoPage.SCOOTER_LOGO)