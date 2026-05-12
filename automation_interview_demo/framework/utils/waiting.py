from __future__ import annotations

import time
from collections.abc import Callable
from typing import TypeVar

T = TypeVar("T")


def eventually(action: Callable[[], T], *, timeout_seconds: float = 5, interval_seconds: float = 0.2) -> T:
    deadline = time.monotonic() + timeout_seconds
    last_error: Exception | None = None

    while time.monotonic() < deadline:
        try:
            return action()
        except Exception as exc:
            last_error = exc
            time.sleep(interval_seconds)

    if last_error:
        raise last_error
    raise TimeoutError("Condition was not met before timeout")
