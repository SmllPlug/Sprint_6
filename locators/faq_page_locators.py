from selenium.webdriver.common.by import By


class FaqLocators:
    PRICE_QUESTION = (
        By.ID,
        'accordion__heading-0'
    )
    PRICE_ANSWER = (
        By.ID,
        'accordion__panel-0'
    )
    ORDER_FEW_QUESTION = (
        By.ID,
        'accordion__heading-1'
    )
    ORDER_FEW_ANSWER = (
        By.ID,
        'accordion__panel-1'
    )
    TIME_RENT_QUESTION = (
        By.ID,
        'accordion__heading-2'
    )
    TIME_RENT_ANSWER = (
        By.ID,
        'accordion__panel-2'
    )
    ORDER_TODAY_QUESTION = (
        By.ID, 
        'accordion__heading-3'
    )
    ORDER_TODAY_ANSWER = (
        By.ID,
        'accordion__panel-3'
    )
    EXTEND_OR_RETURN_QUESTION = (
        By.ID,
        'accordion__heading-4'
    )
    EXTEND_OR_RETURN_ANSWER = (
        By.ID,
        'accordion__panel-4'
    )
    SCOOTER_CHARGER_QUESTION = (
        By.ID,
        'accordion__heading-5'
    )
    SCOOTER_CHARGER_ANSWER = (
        By.ID,
        'accordion__panel-5'
    )
    CANCEL_ORDER_QUESTION = (
        By.ID,
        'accordion__heading-6'
    )
    CANCEL_ORDER_ANSWER = (
        By.ID,
        'accordion__panel-6'
    )
    OUTSIDE_MKAD_QUESTION = (
        By.ID,
        'accordion__heading-7'
    )
    OUTSIDE_MKAD_ANSWER = (
        By.ID,
        'accordion__panel-7'
    )