def total_minutes(sessions):
    return sum(sessions)


if __name__ == "__main__":
    with open("minutes.txt", encoding="utf-8") as file:
        sessions = [int(line) for line in file if line.strip()]
    print(f"За день: {total_minutes(sessions)} мин")
