class TodoNotFoundException(Exception):
    """Exception raised when a Todo item is not found."""
    pass


class UserAlreadyExists(Exception):
    """Exception raised when a user already exists."""
    pass


class InvalidCredentials(Exception):
    """Exception raised when invalid credentials are provided."""
    pass


class InvalidRefreshToken(Exception):
    """Exception raised when refresh token is invalid or expired."""
    pass
