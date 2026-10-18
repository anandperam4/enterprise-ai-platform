# Workflow-state context
# Only include state relevant to the current decision.
# Don't dump the entire LangGraph state object into the prompt.

def build_workflow_context(
    state: dict
) -> dict:

    return {
        "workflow_id": state.get(
            "workflow_id"
        ),

        "current_stage": state.get(
            "current_stage"
        ),

        "intent": state.get(
            "intent"
        ),

        "customer_id": state.get(
            "customer_id"
        ),

        "proposed_action": state.get(
            "proposed_action"
        ),

        "requires_approval": state.get(
            "requires_approval"
        ),
    }