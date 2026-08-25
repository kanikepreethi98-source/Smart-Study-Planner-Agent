def prioritize_subjects(subjects):
    """
    Planner Agent

    Prioritizes subjects based on the number of days
    remaining until the exam.

    Fewer days remaining = higher priority.
    """

    if not subjects:
        return []

    ordered = sorted(
        subjects,
        key=lambda x: x["days_left"]
    )

    return ordered
