from app.services.memory_service import get_customer_memories
from app.services.knowledge_service import search_knowledge
from app.services.conversation_service import get_recent_conversation


def retrieve_context(
    *,
    tenant_id: str,
    customer_id: str,
    session_id: str | None,
    current_request: str,
) -> dict:

    memories = get_customer_memories(
        tenant_id=tenant_id,
        customer_id=customer_id,
    )

    knowledge = search_knowledge(
        tenant_id=tenant_id,
        query=current_request,
        limit=5,
    )

    conversation = get_recent_conversation(
        tenant_id=tenant_id,
        session_id=session_id,
        limit=8,
    )

    return {
        "memories": memories,
        "knowledge": knowledge,
        "conversation": conversation,
    }
    
def retrieve_context_node(state):

    retrieved = retrieve_context(
        tenant_id=state["tenant_id"],
        customer_id=state["customer_id"],
        session_id=state.get("session_id"),
        current_request=state["message"],
    )

    return {
        "retrieved_memory": retrieved["memories"],
        "relevant_documents": retrieved["knowledge"],
        "conversation": retrieved["conversation"],
    }
    
# Graph should be designed to retrieve context from various sources, including customer memories, knowledge base, and recent conversation history. The `retrieve_context` function gathers this information based on the provided tenant ID, customer ID, session ID, and the current request message. The `retrieve_context_node` function then formats this retrieved data into a structured dictionary for further processing in the workflow.

# Input Guardrail
#       ↓
# Retrieve Customer
#       ↓
# Context Retrieval
#       ↓
# Context Builder
#       ↓
#     Agent   


# Application determines tenant
#         ↓
# Database query filters tenant
#         ↓
# Only matching records returned
#         ↓
# Context builder sees those records
#         ↓
# LLM sees only approved context