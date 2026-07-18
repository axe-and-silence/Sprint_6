from locators.main_pages_locators import MainPageLocators


FAQ_LIST = [
    ("Сколько это стоит? И как оплатить?", MainPageLocators.HOW_MUCH_LINE, MainPageLocators.HOW_MUCH_BLOCK),
    ("Хочу сразу несколько самокатов!", MainPageLocators.WANT_MORE_LINE, MainPageLocators.WANT_MORE_BLOCK),
    ("Как рассчитывается время аренды?", MainPageLocators.HOW_TIME_LINE, MainPageLocators.HOW_TIME_BLOCK),
    ("Можно ли заказать самокат прямо на сегодня?", MainPageLocators.CAN_I_NOW_LINE, MainPageLocators.CAN_I_NOW_BLOCK),
    ("Можно ли продлить заказ или вернуть самокат раньше?", MainPageLocators.CAN_I_EXTEND_LINE, MainPageLocators.CAN_I_EXTEND_BLOCK),
    ("Вы привозите зарядку вместе с самокатом?", MainPageLocators.CHARGING_WITH_SCOOTER_LINE, MainPageLocators.CHARGING_WITH_SCOOTER_BLOCK),
    ("Можно ли отменить заказ?", MainPageLocators.CAN_I_ABORD_LINE, MainPageLocators.CAN_I_ABORD_BLOCK),
    ("Я живу за МКАДом, привезёте?", MainPageLocators.I_LIVE_ZAMKAD_LINE, MainPageLocators.I_LIVE_ZAMKAD_BLOCK),
]

FAQ_IDS = [
    "Price_and_payment",
    "Few_scooters",
    "Rent_time",
    "Order_today",
    "Extend_or_return",
    "Charging",
    "Cancel_order",
    "Outside_MKAD",
]