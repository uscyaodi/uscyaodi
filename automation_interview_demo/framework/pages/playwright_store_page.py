from __future__ import annotations

import re

from playwright.sync_api import Page, expect


class PlaywrightStorePage:
    def __init__(self, page: Page, base_url: str) -> None:
        self.page = page
        self.base_url = base_url

    def open(self) -> None:
        self.page.goto(self.base_url)

    def assert_loaded(self) -> None:
        expect(self.page.locator("body")).to_contain_text("Shop")

    def search(self, keyword: str) -> None:
        search_box = self.page.locator(
            "input[type='search'], input[placeholder*='Search'], input[aria-label*='Search']"
        ).first
        search_box.fill(keyword)

    def add_first_product_to_cart(self) -> None:
        self.page.locator("button").filter(has_text=re.compile("add", re.IGNORECASE)).first.click()

    def cart_count_text(self) -> str:
        possible_cart = self.page.locator("[data-testid='cart-count'], .cart-count, #cart-count").first
        if possible_cart.count():
            return possible_cart.inner_text()
        return self.page.locator("body").inner_text()
