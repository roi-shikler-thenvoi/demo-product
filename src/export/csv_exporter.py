"""CSV export service for dashboard data."""

import csv
import io
import logging
from datetime import datetime

from src.dashboard.query_engine import QueryEngine

logger = logging.getLogger(__name__)

# Maximum rows before the export query times out (known limitation).
# TODO: Fix timeout for large datasets — see GitHub issue tracking this
EXPORT_ROW_LIMIT = 500
EXPORT_TIMEOUT_SECONDS = 30


class CSVExporter:
    """Handles CSV export of dashboard data."""

    def __init__(self, query_engine: QueryEngine):
        self.query_engine = query_engine

    async def export_dashboard(
        self,
        dashboard_id: str,
        filters: dict | None = None,
        timeout: int = EXPORT_TIMEOUT_SECONDS,
    ) -> bytes:
        """
        Export dashboard data to CSV.

        Args:
            dashboard_id: Dashboard to export.
            filters: Optional query filters (date range, etc.).
            timeout: Query timeout in seconds.

        Returns:
            CSV file content as bytes.

        Raises:
            ExportTimeoutError: If the query exceeds the timeout.
        """
        logger.info(
            "Starting CSV export for dashboard %s (timeout=%ds)",
            dashboard_id,
            timeout,
        )

        try:
            rows = await self.query_engine.execute(
                dashboard_id=dashboard_id,
                filters=filters,
                timeout=timeout,
            )
        except TimeoutError:
            logger.error(
                "Export query exceeded %ds limit for dashboard %s",
                timeout,
                dashboard_id,
            )
            raise ExportTimeoutError(
                f"Export query exceeded {timeout}s limit. "
                f"Try applying filters to reduce the dataset below {EXPORT_ROW_LIMIT} rows."
            )

        if len(rows) > EXPORT_ROW_LIMIT and not filters:
            logger.warning(
                "Large dataset (%d rows) without filters — may cause timeout",
                len(rows),
            )

        # Write CSV
        output = io.StringIO()
        if rows:
            writer = csv.DictWriter(output, fieldnames=rows[0].keys())
            writer.writeheader()
            writer.writerows(rows)

        logger.info(
            "CSV export complete: %d rows, dashboard %s",
            len(rows),
            dashboard_id,
        )
        return output.getvalue().encode("utf-8")

    async def export_dashboard_paginated(
        self,
        dashboard_id: str,
        filters: dict | None = None,
        page_size: int = 200,
    ) -> bytes:
        """
        Export dashboard data to CSV using paginated queries.

        Streams results page-by-page to avoid timeout on large datasets.
        This replaces the single-query approach that times out on >500 rows.

        Args:
            dashboard_id: Dashboard to export.
            filters: Optional query filters.
            page_size: Rows per page (default: 200).

        Returns:
            CSV file content as bytes.
        """
        logger.info(
            "Starting paginated CSV export for dashboard %s (page_size=%d)",
            dashboard_id,
            page_size,
        )

        all_rows = []
        page = 1

        while True:
            rows = await self.query_engine.execute(
                dashboard_id=dashboard_id,
                filters=filters,
                timeout=EXPORT_TIMEOUT_SECONDS,
                page=page,
                page_size=page_size,
            )
            if not rows:
                break
            all_rows.extend(rows)
            page += 1

            logger.info("Export page %d: %d rows fetched", page - 1, len(rows))

        # Write CSV
        output = io.StringIO()
        if all_rows:
            writer = csv.DictWriter(output, fieldnames=all_rows[0].keys())
            writer.writeheader()
            writer.writerows(all_rows)

        logger.info(
            "Paginated CSV export complete: %d rows, dashboard %s",
            len(all_rows),
            dashboard_id,
        )
        return output.getvalue().encode("utf-8")


class ExportTimeoutError(Exception):
    """Raised when an export query exceeds the timeout."""
    pass
