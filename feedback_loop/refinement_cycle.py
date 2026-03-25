def refinement_cycle(state):

    """
    If reviewer feedback suggests improvement,
    trigger another research cycle.
    """

    feedback = state.get("review_feedback", "").lower()

    keywords = [
        "incorrect",
        "missing",
        "unclear",
        "incomplete",
        "hallucination"
    ]

    for word in keywords:
        if word in feedback:
            return "researcher"

    return "final"