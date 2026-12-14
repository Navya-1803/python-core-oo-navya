"""Dynamically load payment providers."""

from importlib import import_module
from types import ModuleType

from payments.exceptions import ProviderNotFoundError

AVAILABLE_PROVIDERS = ("razorpay", "stripe")


def get_provider(name: str) -> ModuleType:
    """Dynamically import and return the requested payment provider."""

    normalized_name = name.lower().strip()

    if normalized_name not in AVAILABLE_PROVIDERS:
        available = ", ".join(AVAILABLE_PROVIDERS)
        raise ProviderNotFoundError(
            f"'{normalized_name}' not found. Available: {available}"
        )

    module_path = f"payments.providers.{normalized_name}"

    return import_module(module_path)