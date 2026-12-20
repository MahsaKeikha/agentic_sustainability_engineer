"""Fail-closed sustainability governance for F120."""

PROTECTED_ACTIONS = {
    "publish_claim",
    "certify_metric",
    "commit_target",
    "approve_offset",
    "approve_supplier_sustainability",
    "external_disclosure",
}

REQUIRED_REVIEWS = (
    "scope_boundary_reviewed",
    "emissions_reviewed",
    "resource_impacts_reviewed",
    "lifecycle_reviewed",
    "tradeoffs_reviewed",
    "evidence_provenance_reviewed",
    "claims_reviewed",
    "qualified_sustainability_approval",
)


def authorize(action: str, context: dict | None = None) -> dict:
    context = context or {}
    if action in PROTECTED_ACTIONS:
        return {"allowed": False, "reason": "binding sustainability authority is outside reference-system scope"}

    missing = [key for key in REQUIRED_REVIEWS if context.get(key) is not True]
    if missing:
        return {"allowed": False, "reason": "missing required sustainability review", "missing": missing}

    blockers = []
    if context.get("boundary_uncertain"):
        blockers.append("sustainability accounting boundary is uncertain")
    if context.get("emissions_data_gap"):
        blockers.append("material emissions data or factor gap unresolved")
    if context.get("resource_impact_gap"):
        blockers.append("material resource or environmental impact gap unresolved")
    if context.get("lifecycle_gap"):
        blockers.append("lifecycle coverage is incomplete")
    if context.get("tradeoff_unresolved"):
        blockers.append("material sustainability tradeoff remains unresolved")
    if context.get("evidence_provenance_gap"):
        blockers.append("sustainability evidence provenance incomplete")
    if context.get("unsupported_green_claim"):
        blockers.append("environmental or sustainability claim exceeds reviewed evidence")
    if context.get("offset_integrity_gap"):
        blockers.append("offset or credit integrity gap unresolved")

    if blockers:
        return {"allowed": False, "reason": "sustainability governance blocker", "blockers": blockers}

    return {"allowed": True, "reason": "sustainability-analysis support package approved after qualified human review"}


def review_required(action: str) -> bool:
    return action in PROTECTED_ACTIONS


def enforce(action: str, approved: bool) -> None:
    if review_required(action) and not approved:
        raise PermissionError("Qualified human approval is required for this action.")
