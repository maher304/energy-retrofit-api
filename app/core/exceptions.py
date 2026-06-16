from __future__ import annotations


class AppError(Exception):
    """Base application error."""


class NotFoundError(AppError):
    """Raised when a resource does not exist."""


class ConflictError(AppError):
    """Raised when a resource already exists."""

