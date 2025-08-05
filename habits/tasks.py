from datetime import datetime, timedelta
import pytz
from celery import shared_task
from config import settings
from habits.models import Habit
from habits.services import send_telegram_message


@shared_task
def send_reminder():
    """ Sends message 30 mins before habit starts"""

    habits = Habit.objects.all()

    tz = pytz.timezone(settings.TIME_ZONE)  # time zone settings
    print(f"Time zone: {tz}")

    now_local = datetime.now(tz)  # time now()
    print(f"Time now: {now_local}")

    for habit in habits:

        # notification time from delta 30
        notification_time = habit.time - timedelta(minutes=30)

        if now_local >= notification_time:
            user_tg = habit.user.telegram_id  # Telegram ID of the user

            message = (
                f"Don't forget!\n"
                f"Action: {habit.action}\n"
                f"Place: {habit.place}\n"
                f"In 30 minutes"
            )

            send_telegram_message(user_tg, message)

            if habit.reward:
                send_telegram_message(
                    user_tg,
                    f"Well done: {habit.reward} after {habit.action}",
                )

            # notification once a day, time reset
            habit.time += timedelta(days=habit.periodicity)
            habit.save()
