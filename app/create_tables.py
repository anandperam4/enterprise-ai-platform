from app.models.feedback import Feedback
from app.models.improvement import ImprovementRecommendation

from app.services.database import (
    Base,
    engine,
)

from app.models.audit_log import AuditLog


print("Creating database tables...")


Base.metadata.create_all(
    bind=engine
)

print("Tables created.")

Base.metadata.create_all(
    bind=engine
)

# python -m app.create_tables