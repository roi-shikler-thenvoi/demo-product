"""Dashboard widget rendering and configuration."""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Any


class WidgetType(Enum):
    METRIC = "metric"
    CHART = "chart"
    TABLE = "table"
    MAP = "map"
    FUNNEL = "funnel"


@dataclass
class Widget:
    """Dashboard widget configuration."""

    id: str
    widget_type: WidgetType
    title: str
    query: str
    position: dict[str, int] = field(default_factory=lambda: {"x": 0, "y": 0, "w": 6, "h": 4})
    config: dict[str, Any] = field(default_factory=dict)
    refresh_interval: int = 60  # seconds

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "type": self.widget_type.value,
            "title": self.title,
            "query": self.query,
            "position": self.position,
            "config": self.config,
            "refresh_interval": self.refresh_interval,
        }


@dataclass
class Dashboard:
    """Dashboard configuration with widgets."""

    id: str
    title: str
    owner_id: str
    widgets: list[Widget] = field(default_factory=list)
    filters: dict[str, Any] = field(default_factory=dict)
    shared_with: list[str] = field(default_factory=list)

    @property
    def total_rows_estimate(self) -> int:
        """Estimate total rows across all widget queries."""
        return len(self.widgets) * 200
