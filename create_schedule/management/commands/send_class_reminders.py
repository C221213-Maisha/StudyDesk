from django.core.management.base import BaseCommand

from create_schedule.reminders import send_due_reminders


class Command(BaseCommand):
    help = (
        "Sends an email reminder for any class starting within the next "
        "15 minutes. Intended to be run every minute by an external "
        "scheduler (cron, Windows Task Scheduler, etc). Note: if you're "
        "running the dev server locally, this already happens "
        "automatically - you only need this command for a deployment "
        "that isn't using `manage.py runserver`."
    )

    def handle(self, *args, **options):
        sent_count = send_due_reminders()
        if sent_count:
            self.stdout.write(self.style.SUCCESS(f"Sent {sent_count} reminder(s)."))
        else:
            self.stdout.write("No reminders due right now.")