TENANT_RULES = {

    "TENANT-001": [
        "Service appointments require a valid customer record.",
        "Refunds require supervisor approval.",
        "Customer communication should use the preferred contact channel.",
        "Do not promise unavailable appointment times.",
    ],

    "TENANT-002": [
        "Policy changes require human approval.",
        "Do not provide coverage guarantees.",
        "Only authorized employees may initiate policy updates.",
    ],
}

def get_tenant_rules(
    tenant_id: str
) -> list[str]:

    return TENANT_RULES.get(
        tenant_id,
        []
    )
    
# Later, move these rules into PostgreSQL.
# Example future table:
# tenant_rules

# id
# tenant_id
# rule_type
# rule_text
# priority
# active
# created_at    