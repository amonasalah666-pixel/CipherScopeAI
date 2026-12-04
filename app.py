"""Compatibility ASGI entry point; the application is defined in api.py."""

from api import app

__all__ = ["app"]