class PlannerAgent:

    def plan(self, question):

        return {
            "question": question,
            "action": "retrieve_then_answer"
        }
    
    # was gonna be an agent but everything broke