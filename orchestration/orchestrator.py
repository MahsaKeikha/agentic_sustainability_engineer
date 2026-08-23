from AGENTS.resource_agent import run as resource_agent
from AGENTS.emissions_agent import run as emissions_agent
from AGENTS.lifecycle_agent import run as lifecycle_agent
from AGENTS.evidence_agent import run as evidence_agent
from AGENTS.tradeoff_agent import run as tradeoff_agent
from safety.policy import authorize


def orchestrate(case: dict) -> dict:
    """Run specialist analysis and apply the fail-closed sustainability release gate."""
    analyses = [
        resource_agent(case),
        emissions_agent(case),
        lifecycle_agent(case),
        evidence_agent(case),
        tradeoff_agent(case),
    ]
    governance = authorize("release_support_package", case.get("governance", {}))
    return {"analyses": analyses, "governance": governance, "released": governance["allowed"]}
