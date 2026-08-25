def create_schedule(subjects, hours):
    """
    Scheduler Agent

    Allocates the available study hours based on priority.

    Subjects with fewer days remaining receive more priority.
    """

    if not subjects or hours <= 0:
        return []

    hours = int(hours)

    schedule = []

    total_subjects = len(subjects)

    # If there are more hours than subjects,
    # first give at least 1 hour to every subject.
    if hours >= total_subjects:

        # Give one hour to each subject
        allocations = [1] * total_subjects

        remaining_hours = hours - total_subjects

        # Extra hours go to higher-priority subjects
        i = 0

        while remaining_hours > 0:

            allocations[i] += 1
            remaining_hours -= 1

            i += 1

            if i == total_subjects:
                i = 0

    else:

        # If available hours are less than
        # number of subjects, give hours only
        # to the highest-priority subjects.
        allocations = [0] * total_subjects

        for i in range(hours):
            allocations[i] = 1


    # Create readable schedule
    for i, subject in enumerate(subjects):

        if allocations[i] > 0:

            hour = allocations[i]

            if hour == 1:
                text = f"{subject['subject']} - 1 hour"
            else:
                text = f"{subject['subject']} - {hour} hours"

            schedule.append(text)


    # Add revision if enough time is available
    if hours >= 4:

        schedule.append(
            "Revision - 30 minutes"
        )


    # Add break reminder
    if hours >= 2:

        schedule.append(
            "Break - 15 minutes"
        )


    return schedule
