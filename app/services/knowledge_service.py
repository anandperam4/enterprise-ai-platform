def search_knowledge(
    *,
    tenant_id: str,
    query: str,
    limit: int = 5,
):
    ...
    # Every database query MUST filter by tenant_id.
    # This ensures that each tenant's data is isolated and secure.
    
    
    
# SELECT ...
# FROM documents
# WHERE tenant_id = :tenant_id