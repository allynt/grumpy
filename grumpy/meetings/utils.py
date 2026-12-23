import calendar
from datetime import date, datetime, time


def _next_last_day(target_day, target_time):
    # returns a datetime object representing the last occurrence
    # of the target_day at the target_time in the next month

    if not 0 <= target_day <= 6:
        raise ValueError("target_day must be between 0 (Monday) and 6 (Sunday)")

    today = date.today()

    # get the next month & year (accounting for December)
    year = today.year + (today.month // 12)
    month = (today.month % 12) + 1

    # get the last of of next month
    _, last_day = calendar.monthrange(year, month)
    end_of_next_month = date(year, month, last_day)

    # calculate days to subtract to reach the last target_day
    offset = (
        end_of_next_month.weekday() - target_day
    ) % 7  # target_day = 0 (Monday) ... 6 (Sunday)

    return datetime.combine(date(year, month, last_day - offset), target_time)


def next_last_thursday_at_1900():
    target_day = calendar.THURSDAY
    target_time = time(19, 0, 0)
    return _next_last_day(target_day, target_time)
