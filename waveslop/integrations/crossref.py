from typing import Any, Dict, Optional

from waveslop.integrations.base import BaseClient


class CrossrefClient(BaseClient):
    """
    Client for Crossref API (Research Publications).
    """

    BASE_URL = "https://api.crossref.org/"

    def __init__(self, mailto: Optional[str] = None):
        super().__init__(base_url=self.BASE_URL)
        self.mailto = mailto

    def search_works(self, query: str, rows: int = 20, **kwargs) -> Dict[str, Any]:
        """
        Search for works (publications).

        To fetch historical data, use the 'filter' parameter.
        Example: filter="from-pub-date:2025-07-01,until-pub-date:2025-07-31"
        """
        params = {"query": query, "rows": rows}
        if self.mailto:
            params["mailto"] = self.mailto

        params.update(kwargs)
        response = self._get("works", params=params)
        return response.json()
