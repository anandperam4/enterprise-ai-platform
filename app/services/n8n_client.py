# try:

#     result = execute_business_action(...)

# except Exception as error:

#     mark_workflow_failed(
#         state["workflow_id"],
#         error
#     )

#     raise

    
# Add custom LangSmith tracing for your non-LangGraph functions 
# n8n calls
# CRM calls
# RAG retrieval
# authorization checks
# custom business functions

from langsmith import traceable

@traceable(
    name="n8n-webhook-call"
)
def execute_n8n_webhook(
    webhook_path: str,
    payload: dict
):

    return n8n_client.execute_webhook(
        webhook_path,
        payload
    )
    
# 9. Add custom OpenAI spans
# You can also create custom OpenAI trace events.
# For example:    

# Human approval
# RAG lookup
# Authorization
# n8n execution

from agents.tracing import custom_span

def authorization_check(
    action: str,
    role: str
):

    with custom_span(
        name="authorization_check",
        data={
            "action": action,
            "role": role,
        },
    ):

        allowed = (
            role == "admin"
        )

        return allowed
    
    # OpenAI tracing supports custom spans in addition to automatically generated agent, generation, function, guardrail, and handoff spans.
    
    # 10. Be careful with trace metadata
    # Good metadata:
#     metadata={
#     "workflow_id": "WF-...",
#     "tenant_id": "TENANT-001",
#     "environment": "development",
#     }
# Avoid:
    
# customer name
# phone number
# email
# SSN
# medical diagnosis
# insurance policy number
# credit card information
# access token
# API key

# Your tracing system should contain identifiers, not unnecessary personal data.    