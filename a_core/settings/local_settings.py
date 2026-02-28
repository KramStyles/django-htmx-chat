import os
import sys

from .base_settings import *


TESTING = "test" in sys.argv or "PYTEST_VERSION" in os.environ

# DEBUG TOOLBAR
if DEBUG and not TESTING:
    INSTALLED_APPS.append("debug_toolbar")
    # Get position of security middleware and insert after it
    index = MIDDLEWARE.index("django.middleware.security.SecurityMiddleware")
    index += 1
    MIDDLEWARE.insert(index, "debug_toolbar.middleware.DebugToolbarMiddleware")
    INTERNAL_IPS = [
        "127.0.0.1",
    ]

