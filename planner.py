def prioritize_subjects(subjects):
    """
    Planner Agent
    Sort subjects by nearest deadline.
    """
    return sorted(subjects, key=lambda x: x["days_left"])