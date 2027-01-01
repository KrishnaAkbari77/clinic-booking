from django.apps import AppConfig

class AppointmentsConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "appointments"

    # 4. Load signals when Django starts
    def ready(self):
        from . import signals