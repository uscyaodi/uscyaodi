from __future__ import annotations

import pytest

from framework.pages.playwright_store_page import PlaywrightStorePage


@pytest.mark.ui
@pytest.mark.playwright
@pytest.mark.smoke
def test_store_homepage_loads(require_running_app, page, config) -> None:
    store = PlaywrightStorePage(page, config.base_url)
    store.open()
    store.assert_loaded()


@pytest.mark.ui
@pytest.mark.playwright
@pytest.mark.regression
def test_customer_can_add_first_product_to_cart(require_running_app, page, config) -> None:
    store = PlaywrightStorePage(page, config.base_url)
    store.open()
    store.add_first_product_to_cart()
    assert "cart" in store.cart_count_text().lower() or "1" in store.cart_count_text()
