"""Dashboard query engine — executes analytical queries against the database."""

import asyncio
import logging
from typing import Any

logger = logging.getLogger(__name__)


class QueryEngine:
    """Executes dashboard queries with timeout and pagination support."""

    def __init__(self, db_pool):
        self.db_pool = db_pool

    async def execute(
        self,
        dashboard_id: str,
        filters: dict | None = None,
        timeout: int = 30,
        page: int | None = None,
        page_size: int = 100,
    ) -> list[dict[str, Any]]:
        """
        Execute a dashboard query.

        Args:
            dashboard_id: Dashboard configuration ID.
            filters: Optional filters (date_start, date_end, etc.).
            timeout: Query timeout in seconds.
            page: Optional page number for pagination.
            page_size: Rows per page.

        Returns:
            List of row dicts.

        Raises:
            TimeoutError: If the query exceeds the timeout.
        """
        query = self._build_query(dashboard_id, filters, page, page_size)

        logger.info("Executing query for dashboard %s (timeout=%ds)", dashboard_id, timeout)

        try:
            rows = await asyncio.wait_for(
                self._run_query(query),
                timeout=timeout,
            )
        except asyncio.TimeoutError:
            logger.error("Query timeout after %ds for dashboard %s", timeout, dashboard_id)
            raise TimeoutError(f"Query exceeded {timeout}s limit")

        return rows

    def _build_query(
        self,
        dashboard_id: str,
        filters: dict | None,
        page: int | None,
        page_size: int,
    ) -> str:
        """Build SQL query from dashboard config and filters."""
        base = f"SELECT * FROM dashboard_events WHERE dashboard_id = '{dashboard_id}'"

        if filters:
            if "date_start" in filters:
                base += f" AND created_at >= '{filters['date_start']}'"
            if "date_end" in filters:
                base += f" AND created_at <= '{filters['date_end']}'"

        if page is not None:
            offset = (page - 1) * page_size
            base += f" LIMIT {page_size} OFFSET {offset}"

        return base

    async def _run_query(self, query: str) -> list[dict]:
        """Execute the query against the database pool."""
        async with self.db_pool.acquire() as conn:
            rows = await conn.fetch(query)
            return [dict(row) for row in rows]
