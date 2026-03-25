def interrupt_for_review(state):

    print("\n--- HUMAN REVIEW REQUIRED ---\n")

    print("Draft Answer:\n")
    print(state["draft_answer"])

    decision = input("\nApprove answer? (yes/no): ")

    if decision.lower() == "yes":
        return "approved"

    return "needs_revision"