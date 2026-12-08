"""Check declared dependency licenses against a caller-provided policy."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Dependency:
    name: str
    license_id: str | None


@dataclass(frozen=True)
class Violation:
    dependency: str
    reason: str


def check_policy(
    dependencies: list[Dependency],
    *,
    allowed_licenses: set[str],
) -> list[Violation]:
    """Return missing or unapproved declarations in stable input order."""
    violations: list[Violation] = []
    seen: set[str] = set()
    for dependency in dependencies:
        if not dependency.name.strip():
            raise ValueError("dependency name must not be empty")
        if dependency.name in seen:
            raise ValueError(f"duplicate dependency: {dependency.name}")
        seen.add(dependency.name)
        if not dependency.license_id:
            violations.append(Violation(dependency.name, "license declaration is missing"))
        elif dependency.license_id not in allowed_licenses:
            violations.append(Violation(dependency.name, "license is not in the configured allowlist"))
    return violations
