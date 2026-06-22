def create_schedule(subjects, total_hours):
    schedule = []

    n = len(subjects)
    remaining = total_hours

    for i, sub in enumerate(subjects):
        if i == 0:
            hrs = max(2, total_hours // 2)  # Highest priority
        elif i == n - 1:
            hrs = remaining                # Give remaining hours
        else:
            hrs = max(1, remaining // 2)

        hrs = min(hrs, remaining)
        remaining -= hrs

        schedule.append(
            f"{sub['subject']} - Study for {hrs} hour(s)"
        )

    schedule.append("Take a 15-minute break")
    schedule.append("Spend 30 minutes revising today's topics")

    return schedule