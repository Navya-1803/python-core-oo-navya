"""Payment provider exceptions."""


class ProviderNotFoundError(Exception):
    """Raised when a requested payment provider is unavailable."""