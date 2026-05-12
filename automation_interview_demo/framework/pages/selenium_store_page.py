from __future__ import annotations

from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class SeleniumStorePage:
    def __init__(self, driver: WebDriver, base_url: str, timeout_seconds: int = 10) -> None:
        self.driver = driver
        self.base_url = base_url
        self.wait = WebDriverWait(driver, timeout_seconds)

    def open(self) -> None:
        self.driver.get(self.base_url)

    def assert_loaded(self) -> None:
        self.wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))
        assert "shop" in self.driver.page_source.lower() or "product" in self.driver.page_source.lower()

    def search(self, keyword: str) -> None:
        selectors = [
            (By.CSS_SELECTOR, "input[type='search']"),
            (By.CSS_SELECTOR, "input[placeholder*='Search']"),
            (By.CSS_SELECTOR, "input[aria-label*='Search']"),
        ]
        for selector in selectors:
            elements = self.driver.find_elements(*selector)
            if elements:
                elements[0].clear()
                elements[0].send_keys(keyword)
                return
        raise AssertionError("Search input was not found")

    def add_first_product_to_cart(self) -> None:
        buttons = self.driver.find_elements(By.TAG_NAME, "button")
        for button in buttons:
            if "add" in button.text.lower():
                button.click()
                return
        raise AssertionError("Add-to-cart button was not found")
