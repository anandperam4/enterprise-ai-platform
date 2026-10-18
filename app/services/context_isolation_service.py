class ContextIsolationError(Exception):
    pass


def validate_tenant_context(
    *,
    request_tenant_id: str,
    record_tenant_id: str,
):

    if request_tenant_id != record_tenant_id:
        raise ContextIsolationError(
            "Tenant context isolation violation"
        )
        
        
# Context Retrieval
# = finds relevant information

# Context Isolation
# = controls what the request is allowed to retrieve

# Context Builder
# = decides what retrieved information the model actually sees       