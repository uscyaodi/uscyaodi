from __future__ import annotations

from pathlib import Path
from urllib.error import URLError
from urllib.request import urlopen

import pytest

from framework.config import TestConfig


def pytest_addoption(parser: pytest.Parser) -> None:
    parser.addoption("--base-url", action="store", default=None, help="Application base URL")
    parser.addoption("--browser", action="store", default=None, help="Browser: chromium, chrome, firefox, edge")
    parser.addoption("--headed", action="store", default=None, help="Run browsers headed: true/false")


@pytest.fixture(scope="session")
def config(pytestconfig: pytest.Config) -> TestConfig:
    return TestConfig.from_env(
        base_url=pytestconfig.getoption("--base-url"),
        browser=pytestconfig.getoption("--browser"),
        headless=None if pytestconfig.getoption("--headed") is None else not _as_cli_bool(pytestconfig.getoption("--headed")),
    )


@pytest.fixture(scope="session")
def artifact_dir() -> Path:
    path = Path("reports")
    path.mkdir(exist_ok=True)
    return path


@pytest.fixture(scope="session")
def app_is_available(config: TestConfig) -> bool:
    try:
        with urlopen(config.base_url, timeout=2) as response:
            return 200 <= response.status < 500
    except (OSError, URLError):
        return False


@pytest.fixture()
def require_running_app(app_is_available: bool, config: TestConfig) -> None:
    if not app_is_available:
        pytest.skip(f"Application is not reachable at {config.base_url}")


def _as_cli_bool(value: str) -> bool:
    return value.strip().lower() in {"1", "true", "yes", "y", "on"}


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item: pytest.Item, call: pytest.CallInfo[object]) -> None:
    outcome = yield
    report = outcome.get_result()
    setattr(item, f"rep_{report.when}", report)
    if report.when == "call" and report.failed:
        item.user_properties.append(("failure", str(call.excinfo.value) if call.excinfo else "unknown"))
