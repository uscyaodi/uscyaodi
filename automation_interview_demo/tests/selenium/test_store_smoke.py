from __future__ import annotations

import pytest

from framework.pages.selenium_store_page import SeleniumStorePage


@pytest.mark.ui
@pytest.mark.selenium
@pytest.mark.smoke
def test_store_homepage_loads_with_selenium(require_running_app, driver, config) -> None:
    store = SeleniumStorePage(driver, config.base_url)
    store.open()
    store.assert_loaded()
