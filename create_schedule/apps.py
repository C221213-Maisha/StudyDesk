import sys

from django.apps import AppConfig
from django.conf import settings


class CreateScheduleConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'create_schedule'

    def ready(self):
        # Only start the background reminder scheduler when actually serving
        # requests - not during migrate/makemigrations/shell/tests, and not
        # twice in the dev-server's autoreloader parent process.
        import os

        if 'runserver' not in sys.argv:
            return
        if settings.DEBUG and os.environ.get('RUN_MAIN') != 'true':
            return

        from . import scheduler
        scheduler.start()