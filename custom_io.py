def int_input(prompt: str, default: int) -> int:
    i = input(prompt)
    return int(i) if i.isdigit() else default


def select_week() -> tuple[int, int]:
    from datetime import datetime, timedelta, timezone

    from data import postseason_week, season_info

    year = int_input("Year: ", 2024)
    start, weeks, start_postseason, end = season_info(f"{year}.csv")
    now = datetime.now(timezone.utc)
    past = now > start_postseason
    print(f"The regular season in {year} ha{'s' if now < end else 'd'} {weeks} weeks.")
    print(
        f"The postseason beg{'an' if now > start_postseason else 'ins'} on {start_postseason.date()}."
    )
    if start_postseason < now < end:
        last_week = int(postseason_week(now, start_postseason, weeks))
        print(f"Last week was week {last_week}.")
    if now > end:
        end_week = int(postseason_week(end, start_postseason, weeks))
        print(f"The season ended on week {end_week}.")

    week = int_input("Week: ", 21)
    return year, week
