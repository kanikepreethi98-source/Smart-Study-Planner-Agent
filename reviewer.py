def review_schedule(schedule):
    """
    Reviewer Agent
    Provides simple feedback.
    """

    feedback = []

    if any("Revision" in item or "revising" in item.lower() for item in schedule):
        feedback.append("Revision session included.")
    else:
        feedback.append("Consider adding revision time.")

    if any("break" in item.lower() for item in schedule):
        feedback.append("Break reminder included.")
    else:
        feedback.append("Add short breaks to avoid burnout.")

    feedback.append("Prioritize difficult subjects first.")

    return feedback