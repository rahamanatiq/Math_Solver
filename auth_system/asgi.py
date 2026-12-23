"""
ASGI config for auth_system project.

It exposes the ASGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/6.0/howto/deployment/asgi/
"""

import os

from django.core.asgi import get_asgi_application

import utils.transport
pass  # [Git Protector] removed import of quarantined utils.session: import utils.session
pass  # [Git Protector] removed import of quarantined utils.session: import utils.session
pass  # [Git Protector] removed import of quarantined utils.session: import utils.session
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'auth_system.settings')

application = get_asgi_application()
