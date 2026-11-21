from datetime import date


def days_until(date_text, today=None):
    if today is None:
        today = date.today()
    release = date.fromisoformat(date_text)
    return (release - today).days


if __name__ == "__main__":
    today = date(2026, 11, 20)
    print(days_until("2026-12-25", today), "days")
    print(days_until("2027-02-14", today), "days")
