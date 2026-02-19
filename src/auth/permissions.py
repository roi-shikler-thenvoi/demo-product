"""Plan-based feature permissions."""

from __future__ import annotations

from enum import Enum


class Plan(Enum):
    FREE = "free"
    PRO = "pro"
    ENTERPRISE = "enterprise"


# Features available per plan.
PLAN_FEATURES: dict[Plan, set[str]] = {
    Plan.FREE: {
        "dashboard",
        "dashboard:view",
        "dashboard:create",
    },
    Plan.PRO: {
        "dashboard",
        "dashboard:view",
        "dashboard:create",
        "dashboard:share",
        "csv_export",
        "api_access",
        "custom_widgets",
    },
    Plan.ENTERPRISE: {
        "dashboard",
        "dashboard:view",
        "dashboard:create",
        "dashboard:share",
        "csv_export",
        "api_access",
        "custom_widgets",
        "sso",
        "audit_log",
        "custom_branding",
        "priority_support",
    },
}

# Row limits per plan.
PLAN_ROW_LIMITS: dict[Plan, int] = {
    Plan.FREE: 100,
    Plan.PRO: 10_000,
    Plan.ENTERPRISE: -1,  # Unlimited
}


def has_feature(plan: Plan, feature: str) -> bool:
    """Check if a plan includes a specific feature."""
    return feature in PLAN_FEATURES.get(plan, set())


def get_row_limit(plan: Plan) -> int:
    """Get the row limit for a plan. Returns -1 for unlimited."""
    return PLAN_ROW_LIMITS.get(plan, 100)
