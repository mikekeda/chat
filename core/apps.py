from django.apps import AppConfig


class CoreConfig(AppConfig):
    name = "core"

    def ready(self):
        # Register user_logged_in/user_logged_out receivers explicitly instead
        # of relying on another module importing core.signals as a side effect.
        from core import signals  # noqa: F401  pylint: disable=unused-import
