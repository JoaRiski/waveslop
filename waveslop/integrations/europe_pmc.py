from typing import Any, Dict, Optional

from waveslop.integrations.base import BaseClient


class EuropePmcClient(BaseClient):
    """
    Client for Europe PMC API.
    """

    BASE_URL = "https://www.ebi.ac.uk/europepmc/webservices/rest/"

    def __init__(self):
        super().__init__(base_url=self.BASE_URL)

    def search(
        self,
        query: str,
        result_type: str = "lite",
        page_size: int = 25,
        format: str = "json",
        **kwargs
    ) -> Dict[str, Any]:
        """
        Search for publications.

        To fetch historical data, include date filters in the query string.
        Example: query="cyanobacteria AND FIRST_PDATE:[2025-07-01 TO 2025-07-31]"
        """
        params = {
            "query": query,
            "resultType": result_type,
            "pageSize": page_size,
            "format": format,
        }
        params.update(kwargs)
        response = self._get("search", params=params)
        return response.json()
