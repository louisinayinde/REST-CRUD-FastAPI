"""Custom exceptions for the application."""

from typing import Any, Dict, Optional


class BaseAPIException(Exception):
    """Base exception for API errors."""
    
    def __init__(
        self,
        message: str,
        status_code: int = 500,
        details: Optional[Dict[str, Any]] = None
    ):
        self.message = message
        self.status_code = status_code
        self.details = details or {}
        super().__init__(self.message)


class ValidationError(BaseAPIException):
    """Raised when validation fails."""
    
    def __init__(self, message: str, details: Optional[Dict[str, Any]] = None):
        super().__init__(message, status_code=422, details=details)


class NotFoundError(BaseAPIException):
    """Raised when a resource is not found."""
    
    def __init__(self, resource: str, identifier: Any):
        message = f"{resource} with identifier '{identifier}' not found"
        super().__init__(message, status_code=404)


class ConflictError(BaseAPIException):
    """Raised when there's a conflict (e.g., duplicate resource)."""
    
    def __init__(self, message: str, details: Optional[Dict[str, Any]] = None):
        super().__init__(message, status_code=409, details=details)


class UnauthorizedError(BaseAPIException):
    """Raised when authentication is required."""
    
    def __init__(self, message: str = "Authentication required"):
        super().__init__(message, status_code=401)


class ForbiddenError(BaseAPIException):
    """Raised when access is forbidden."""
    
    def __init__(self, message: str = "Access forbidden"):
        super().__init__(message, status_code=403)


class InternalServerError(BaseAPIException):
    """Raised when an internal server error occurs."""
    
    def __init__(self, message: str = "Internal server error"):
        super().__init__(message, status_code=500)

