from __future__ import annotations

from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.edge.options import Options as EdgeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions

from framework.config import TestConfig


def create_selenium_driver(config: TestConfig) -> webdriver.Remote:
    browser = config.browser.lower()

    if browser in {"chrome", "chromium"}:
        options = ChromeOptions()
        if config.headless:
            options.add_argument("--headless=new")
        options.add_argument("--window-size=1440,1000")
        driver = webdriver.Chrome(options=options)
    elif browser == "edge":
        options = EdgeOptions()
        if config.headless:
            options.add_argument("--headless=new")
        options.add_argument("--window-size=1440,1000")
        driver = webdriver.Edge(options=options)
    elif browser == "firefox":
        options = FirefoxOptions()
        if config.headless:
            options.add_argument("-headless")
        driver = webdriver.Firefox(options=options)
        driver.set_window_size(1440, 1000)
    else:
        raise ValueError(f"Unsupported Selenium browser: {config.browser}")

    driver.implicitly_wait(0)
    driver.set_page_load_timeout(max(5, config.default_timeout_ms // 1000))
    return driver
