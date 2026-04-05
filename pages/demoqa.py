from pages.base_page import BasePage
from components.elements import WebElement


class DemoQA(BasePage):
    def __init__(self, driver, base_url='https://demoqa.com/'):
        super().__init__(driver, base_url)

        self.footer = WebElement(self, locator='footer span')
        self.elements_button = WebElement(self, locator='div.card.mt-4.top-card:nth-child(1)')
        self.center_text = WebElement(self, locator='div.home-body div')