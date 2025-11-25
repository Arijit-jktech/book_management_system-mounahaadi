from .books import router as books
from .recommendations import router as recommendations
from .auth import router as auth

__all__ = ["books", "recommendations", "auth"]
