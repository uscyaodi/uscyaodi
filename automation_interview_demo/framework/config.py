from __future__ import annotations

import os
from dataclasses import dataclass


def _as_bool(value: str | bool | None, default: bool) -> bool:
    if value is None:
        return default
    if isinstance(value, bool):
        return value
    return value.strip().lower() in {"1", "true", "yes", "y", "on"}


@dataclass(frozen=True)
class TestConfig:
    base_url: str = "http://localhost:3000"
    browser: str = "chromium"
    headless: bool = True
    default_timeout_ms: int = 10_000
    slow_mo_ms: int = 0

    @classmethod
    def from_env(
        cls,
        *,
        base_url: str | None = None,
        browser: str | None = None,
        headless: str | bool | None = None,
    ) -> "TestConfig":
        return cls(
            base_url=(base_url or os.getenv("BASE_URL") or cls.base_url).rstrip("/"),
            browser=browser or os.getenv("BROWSER") or cls.browser,
            headless=_as_bool(headless if headless is not None else os.getenv("HEADLESS"), cls.headless),
            default_timeout_ms=int(os.getenv("DEFAULT_TIMEOUT_MS", str(cls.default_timeout_ms))),
            slow_mo_ms=int(os.getenv("SLOW_MO_MS", str(cls.slow_mo_ms))),
        )
