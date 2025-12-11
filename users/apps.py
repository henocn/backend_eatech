from django.apps import AppConfig


class UsersConfig(AppConfig):
    name = 'users'
    default_auto_field = 'django.db.models.AutoField'

    def ready(self):
        # Import signals to ensure token creation on user registration
        try:
            import users.signals  # noqa: F401
        except Exception:
            pass
