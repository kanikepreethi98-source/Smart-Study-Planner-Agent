def review_schedule(schedule, hours):
    """
    Reviewer Agent

    Reviews the generated schedule and provides
    suggestions for improvement.
    """

    feedback = []

    if not schedule:

        feedback.append(
            "No study schedule was generated."
        )

        return feedback


    feedback.append(
        "Schedule generated successfully."
    )


    # Revision recommendation
    has_revision = any(
        "Revision" in item
        for item in schedule
    )

    if has_revision:

        feedback.append(
            "Revision session has been included."
        )

    else:

        feedback.append(
            "Try to keep some time for revision."
        )


    # Break recommendation
    has_break = any(
        "Break" in item
        for item in schedule
    )

    if has_break:

        feedback.append(
            "Break time has been included to avoid fatigue."
        )

    else:

        feedback.append(
            "Take short breaks between study sessions."
        )


    # Priority recommendation
    feedback.append(
        "Focus first on subjects with nearer exam deadlines."
    )


    # Hours feedback
    feedback.append(
        f"You have {hours} study hour(s) available today."
    )


    return feedback
