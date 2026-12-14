"""Retry and TTL cache decorators."""

import time
from collections.abc import Callable
from functools import wraps
from typing import ParamSpec, TypeVar

P = ParamSpec("P")
T = TypeVar("T")


def retry(
    times: int = 3,
    sleep_func: Callable[[float], None] = time.sleep,
) -> Callable[[Callable[P, T]], Callable[P, T]]:
    """Retry a function when it raises an exception."""

    if times < 1:
        raise ValueError("Retry count must be at least 1.")

    def decorator(func: Callable[P, T]) -> Callable[P, T]:
        @wraps(func)
        def wrapper(*args: P.args, **kwargs: P.kwargs) -> T:
            for attempt in range(1, times + 1):
                try:
                    return func(*args, **kwargs)
                except Exception:
                    print(f"attempt {attempt} failed")

                    if attempt == times:
                        raise

                    sleep_func(0)

            raise RuntimeError("Retry attempts exhausted.")

        return wrapper

    return decorator


def ttl_cache(
    seconds: float = 60,
    clock: Callable[[], float] = time.monotonic,
) -> Callable[[Callable[P, T]], Callable[P, T]]:
    """Cache successful function results for a specified duration."""

    if seconds <= 0:
        raise ValueError("Cache duration must be positive.")

    def decorator(func: Callable[P, T]) -> Callable[P, T]:
        cache: dict[tuple[object, ...], tuple[float, T]] = {}

        @wraps(func)
        def wrapper(*args: P.args, **kwargs: P.kwargs) -> T:
            key: tuple[object, ...] = (
                args,
                tuple(sorted(kwargs.items())),
            )

            current_time = clock()

            if key in cache:
                cached_time, cached_result = cache[key]

                if current_time - cached_time < seconds:
                    print("cache hit")
                    return cached_result

                del cache[key]

            result = func(*args, **kwargs)
            cache[key] = (clock(), result)

            return result

        return wrapper

    return decorator