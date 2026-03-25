class SupervisorAgent:

    def route(self, state):

        if not state.get("draft_answer"):
            return "researcher"

        if not state.get("review_feedback"):
            return "reviewer"

        return "final"