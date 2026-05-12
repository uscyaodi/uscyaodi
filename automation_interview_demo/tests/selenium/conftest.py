from __future__ import annotations

from pathlib import Path

import pytest

from framework.config import TestConfig
from framework.driver_factory import create_selenium_driver


@pytest.fixture()
def driver(request: pytest.FixtureRequest, config: TestConfig, artifact_dir: Path):
    selenium_config = TestConfig(
        base_url=config.base_url,
        browser="chrome" if config.browser == "chromium" else config.browser,
        headless=config.headless,
        default_timeout_ms=config.default_timeout_ms,
        slow_mo_ms=config.slow_mo_ms,
    )
    driver = create_selenium_driver(selenium_config)
    yield driver
    failed = getattr(request.node, "rep_call", None) and request.node.rep_call.failed
    if failed:
        safe_name = request.node.name.replace("/", "_").replace("\\", "_")
        driver.save_screenshot(str(artifact_dir / f"{safe_name}-selenium.png"))
    driver.quit()
