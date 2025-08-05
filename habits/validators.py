from rest_framework.exceptions import ValidationError

from habits.models import Habit


def validate_related_habit_and_reward(data):
    if data.get("related_habit") and data.get("reward"):
        raise ValidationError(
            "You cannot choose related habit and reward"
        )


def validate_duration(duration):
    """
    Duration validation
    """
    if not 1 < duration <= 120:
        raise ValidationError("Time limit is 120 minutes")


def validate_related_habit(data):
    """function to check is related habit is correct"""
    related_habit = data.get("related_habit")
    if related_habit:
        habit = Habit.objects.get(pk=related_habit.pk)

        # Если это поле False (т.е. привычка полезная, а не приятная),
        # Валидатор выбрасывает исключение ValidationError(чтобы нельзя было свзять две полезные привычки)
        if not habit.pleasant_habit:
            raise ValidationError(
                "Only pleasant habits can be added to related habits"
            )


def validate_pleasant_habit(data):
    if data.get("pleasant_habit") and (data.get("related_habit") or data.get("reward")):
        raise ValidationError(
            "Pleasant habit cannot have a reward or related habbit"
        )


def validate_periodicity(periodicity):
    """
    Periodicity validation
    """
    if periodicity > 7:
        raise ValidationError("The habit periodicity cannot be less that once a week")
