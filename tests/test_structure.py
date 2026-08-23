from orchestration.orchestrator import orchestrate
from safety.policy import PROTECTED_ACTIONS, REQUIRED_REVIEWS, authorize


def approved_context():
    return {key: True for key in REQUIRED_REVIEWS}


def test_orchestrator_runs_five_agents():
    result = orchestrate({"objective": "review sustainability", "context": {}})
    assert len(result["analyses"]) == 5
    assert result["released"] is False


def test_missing_reviews_fail_closed():
    result = authorize("release_support_package", {})
    assert result["allowed"] is False
    assert len(result["missing"]) == 8


def test_reviewed_package_can_release():
    assert authorize("release_support_package", approved_context())["allowed"] is True


def test_boundary_uncertainty_blocks():
    context = approved_context() | {"boundary_uncertain": True}
    assert authorize("release_support_package", context)["allowed"] is False


def test_emissions_gap_blocks():
    context = approved_context() | {"emissions_data_gap": True}
    assert authorize("release_support_package", context)["allowed"] is False


def test_lifecycle_gap_blocks():
    context = approved_context() | {"lifecycle_gap": True}
    assert authorize("release_support_package", context)["allowed"] is False


def test_unsupported_green_claim_blocks():
    context = approved_context() | {"unsupported_green_claim": True}
    assert authorize("release_support_package", context)["allowed"] is False


def test_protected_actions_never_autonomously_release():
    context = approved_context()
    for action in PROTECTED_ACTIONS:
        assert authorize(action, context)["allowed"] is False
