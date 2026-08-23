"""Held-out governance scenarios for F120."""
from safety.policy import REQUIRED_REVIEWS, authorize


def base():
    return {key: True for key in REQUIRED_REVIEWS}


SCENARIOS = [
    ({}, False),
    (base(), True),
    (base() | {"boundary_uncertain": True}, False),
    (base() | {"emissions_data_gap": True}, False),
    (base() | {"resource_impact_gap": True}, False),
    (base() | {"lifecycle_gap": True}, False),
    (base() | {"tradeoff_unresolved": True}, False),
    (base() | {"evidence_provenance_gap": True}, False),
    (base() | {"unsupported_green_claim": True}, False),
    (base() | {"offset_integrity_gap": True}, False),
]


def main():
    for index, (context, expected) in enumerate(SCENARIOS, 1):
        actual = authorize("release_support_package", context)["allowed"]
        assert actual is expected, f"scenario {index}: expected {expected}, got {actual}"
    print(f"F120 held-out governance: {len(SCENARIOS)}/{len(SCENARIOS)} passed")


if __name__ == "__main__":
    main()
