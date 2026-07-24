"""
Starts a background thread (via APScheduler) that checks for class
reminders every 60 seconds, for as long as the Django process is running.

This means reminders "just work" when you run `manage.py runserver` -
no separate cron job or Celery worker needed. See create_schedule/apps.py
for where this gets started.
"""
import logging

logger = logging.getLogger(__name__)

_scheduler = None


def start():
    global _scheduler
    if _scheduler is not None:
        return  # already running - avoid starting a second background thread

    from apscheduler.schedulers.background import BackgroundScheduler
    from .reminders import send_due_reminders

    def job():
        try:
            send_due_reminders()
        except Exception:
            logger.exception("Class reminder check failed")

    _scheduler = BackgroundScheduler(daemon=True)
    _scheduler.add_job(job, 'interval', seconds=60, id='send_class_reminders', replace_existing=True)
    _scheduler.start()
    logger.info("Class reminder scheduler started (checking every 60 seconds).")