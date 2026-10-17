from dataclasses import dataclass, field


@dataclass
class GuardrailResult:
    allowed: bool
    reason: str | None = None
    violations: list[str] = field(default_factory=list)


class GuardrailViolation(Exception):

    def __init__(
        self,
        message: str,
        violations: list[str] | None = None,
    ):
        super().__init__(message)

        self.message = message
        self.violations = violations or []