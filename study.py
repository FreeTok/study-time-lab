def total_minutes(sessions):
    return sum(sessions)


def format_duration(minutes):
    hours, rest = divmod(minutes, 60)
    return f"{hours} ч {rest} мин"


if __name__ == "__main__":
    with open("minutes.txt", encoding="utf-8") as file:
        sessions = [int(line) for line in file if line.strip()]
    print(f"Учебное время за день: {format_duration(total_minutes(sessions))}")
