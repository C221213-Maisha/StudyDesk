"""
Class reminder logic: finds classes starting in the next 15 minutes and
emails the logged-in user who owns each schedule entry.

This is called two ways:
1. By the in-process scheduler (create_schedule/scheduler.py), which runs
   automatically every 60 seconds while `manage.py runserver` is running.
2. By the management command `send_class_reminders`, for anyone who'd
   rather trigger it from an external cron job instead.
"""
import logging
from datetime import datetime

from django.core.mail import send_mail
from django.conf import settings
from django.utils import timezone

from .models import ClassSchedule

logger = logging.getLogger(__name__)

REMINDER_WINDOW_MINUTES = 15


def _parse_class_time(raw_value):
    """class_time is stored as a CharField (e.g. '09:00:00' or '09:00')."""
    for fmt in ("%H:%M:%S", "%H:%M"):
        try:
            return datetime.strptime(raw_value.strip(), fmt).time()
        except (ValueError, AttributeError):
            continue
    return None


def get_due_reminders(now=None):
    """Return ClassSchedule entries starting within the reminder window,
    for the current weekday, that haven't already been reminded today."""
    now = now or timezone.localtime(timezone.now())
    today = now.date()
    today_weekday_name = now.strftime("%A")  # e.g. "Monday"

    due = []
    candidates = ClassSchedule.objects.filter(day=today_weekday_name).exclude(
        last_reminder_sent=today
    )
    for schedule in candidates:
        class_time = _parse_class_time(schedule.class_time)
        if not class_time:
            logger.warning(
                "Skipping schedule #%s: unparseable class_time %r",
                schedule.id, schedule.class_time,
            )
            continue

        class_dt = now.replace(
            hour=class_time.hour, minute=class_time.minute,
            second=0, microsecond=0,
        )
        minutes_until_class = (class_dt - now).total_seconds() / 60

        if 0 <= minutes_until_class <= REMINDER_WINDOW_MINUTES:
            due.append(schedule)

    return due


def send_due_reminders(now=None):
    """Send reminder emails for every due class, and mark them as sent."""
    due = get_due_reminders(now=now)
    sent_count = 0

    for schedule in due:
        recipient_email = schedule.user.email
        if not recipient_email:
            continue

        subject = f"Reminder: {schedule.course_name} starts in 15 minutes"
        message = (
            f"Hi {schedule.user.name},\n\n"
            f"Your class \"{schedule.course_name}\" with {schedule.teacher_name} "
            f"starts at {schedule.class_time} in room {schedule.classroom_number}.\n\n"
            "- Study Desk"
        )

        try:
            send_mail(
                subject=subject,
                message=message,
                from_email=settings.EMAIL_HOST_USER or None,
                recipient_list=[recipient_email],
                fail_silently=False,
            )
            schedule.last_reminder_sent = timezone.localtime(timezone.now()).date()
            schedule.save(update_fields=['last_reminder_sent'])
            sent_count += 1
        except Exception:
            # Don't let one bad email (bad SMTP creds, network blip, etc.)
            # crash the whole reminder run - log it and keep going.
            logger.exception(
                "Failed to send class reminder for schedule #%s to %s",
                schedule.id, recipient_email,
            )

    return sent_count