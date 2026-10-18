# query = (
#     db.query(AgentMemory)
#     .filter(
#         AgentMemory.tenant_id == tenant_id,
#         AgentMemory.customer_id == customer_id,
#     )
# )

# SELECT ...
# FROM agent_memories
# WHERE tenant_id = :tenant_id
# AND customer_id = :customer_id