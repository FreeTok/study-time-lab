def total_minutes(sessions):
    return sum(sessions)


def format_duration(minutes):
    hours, rest = divmod(minutes, 60)
    return f"{hours} ч {rest} мин"


def average_minutes(sessions):
    if not sessions:
        return 0
    return total_minutes(sessions) / len(sessions)


def summary(sessions):
    duration = format_duration(total_minutes(sessions))
    return (
        f"Учебное время за день: {duration}\n"
        f"Занятий: {len(sessions)}\n"
        f"В среднем: {average_minutes(sessions):.1f} мин"
    )


if __name__ == "__main__":
    with open("minutes.txt", encoding="utf-8") as file:
        sessions = [int(line) for line in file if line.strip()]
    print(summary(sessions))
