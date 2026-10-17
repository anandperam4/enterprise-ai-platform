from app.services.evaluation_service import (
    get_feedback_summary,
    recommend_improvements,
)


TENANT_ID = "TENANT-001"


summary = get_feedback_summary(
    TENANT_ID
)


print(
    "Feedback summary:"
)

print(summary)


recommendations = (
    recommend_improvements(
        TENANT_ID
    )
)


print(
    "Recommendations created:",
    len(recommendations)
)

# python -m app.jobs.evaluate_feedback

# Later this can run through:
    
# Cron
# Azure Function
# Celery
# GitHub Actions
# scheduled worker

# Don't add that complexity yet.    