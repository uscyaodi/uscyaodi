from __future__ import annotations

from pathlib import Path

import pytest
from playwright.sync_api import Browser, Page, sync_playwright

from framework.config import TestConfig


@pytest.fixture(scope="session")
def browser(config: TestConfig) -> Browser:
    with sync_playwright() as playwright:
        browser_type = getattr(playwright, "chromium" if config.browser == "chrome" else config.browser)
        browser = browser_type.launch(headless=config.headless, slow_mo=config.slow_mo_ms)
        yield browser
        browser.close()


@pytest.fixture()
def page(request: pytest.FixtureRequest, browser: Browser, config: TestConfig, artifact_dir: Path) -> Page:
    context = browser.new_context(viewport={"width": 1440, "height": 1000})
    context.tracing.start(screenshots=True, snapshots=True, sources=True)
    page = context.new_page()
    page.set_default_timeout(config.default_timeout_ms)
    yield page
    failed = getattr(request.node, "rep_call", None) and request.node.rep_call.failed
    if failed:
        safe_name = request.node.name.replace("/", "_").replace("\\", "_")
        page.screenshot(path=artifact_dir / f"{safe_name}-playwright.png", full_page=True)
        context.tracing.stop(path=artifact_dir / f"{safe_name}-trace.zip")
    else:
        context.tracing.stop()
    context.close()
