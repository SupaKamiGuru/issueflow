class DomainError(Exception):
    """Base class for domain and application rule violations."""


class ValidationError(DomainError):
    """Raised when a domain object or command contains invalid data."""


class NotFoundError(DomainError):
    """Raised when a required entity does not exist."""


class InvalidStatusTransitionError(DomainError):
    """Raised when a ticket status change breaks a business rule."""

