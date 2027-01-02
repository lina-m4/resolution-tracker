# New Year's Resolution Tracker
# Write your program in this file. It's the one you turn in.
# Work in order: Level 1 first, then 2, 3, 4, 5. Run "python check.py" any time.
#
# My plan: Complete one level each day and at least two bonuses.
#

from datetime import date, timedelta

from data import CHECKINS, GOALS, RAW_LOG, TODAY


# -------- Level 1 --------
# How many different days have a check in for this resolution.
def days_done(checkins, resolution):
    days = set()
    for d, r in checkins:
        if r == resolution:
            days.add(d)
    return len(days)


# -------- Level 2 --------
# (longest, current) streak of days in a row. A missed day breaks it.
def daily_streaks(checkins, resolution, today):
    days = []
    for d, r in checkins:
        if r == resolution:
            if d not in days:
                days.append(d)
    if len(days) == 0:
        return (0,0)

    days.sort()

# Finds longest streak
    longest = 1
    run = 1
    for i in range(len(days)-1):
        day1 = date.fromisoformat(days[i])
        day2 = date.fromisoformat(days[i+1])
        diff = day2 - day1
        if diff.days == 1:
            run += 1
            if run > longest:
                longest = run
        else:
            run = 1

# Finds current streak
    t = date.fromisoformat(today)
    current = 0
    
    if t.isoformat() not in days:
        t = t - timedelta(days=1)

    while t.isoformat() in days:
        current += 1
        t = t - timedelta(days=1)

    return (longest, current)


# -------- Level 3 --------
# Same as Level 2, with one freeze per calendar month.
def freeze_streaks(checkins, resolution, today):
    days = []
    for d, r in checkins:
        if r == resolution:
            if d not in days:
                days.append(d)
    if len(days) == 0:
        return (0,0)
    
    days.sort()
    
    longest = 0
    current = 0
    freeze_months = []

    t = date.fromisoformat(today)

    if today not in days:
        t = t - timedelta(days=1)

    start_day = date.fromisoformat(days[0])

    while start_day <= t:
        check_str = start_day.isoformat()

        if check_str in days:
            current += 1

            if current > longest:
                longest = current

        else:
            month = (start_day.year, start_day.month)

            if month not in freeze_months:
                freeze_months.append(month)
            else:
                current = 0

        start_day += timedelta(days=1)

    return (longest, current)


# -------- Level 4 --------
# (longest, current) streak of weeks in a row that met the goal.
def weekly_streaks(checkins, resolution, per_week, today):
    return None


# -------- Level 5 --------
# Turn the messy log into check ins. Returns (checkins, bad_lines).
def clean_log(lines, goals, today):
    return None


# One row per resolution: (resolution, days, longest, current, unit).
def report(lines, goals, today):
    return None


if __name__ == "__main__":
    # Try your functions here.
    print(days_done(CHECKINS, "read"))
