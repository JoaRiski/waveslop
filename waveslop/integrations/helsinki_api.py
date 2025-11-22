from typing import Any, Dict, Optional

from waveslop.integrations.base import BaseClient


class HelsinkiApiClient(BaseClient):
    """
    Generic client for Helsinki Region APIs (api.hel.fi).

    Since specific cyanobacteria endpoints vary or are not permanently confirmed,
    this client provides a generic interface to query any endpoint under api.hel.fi.
    """

    BASE_URL = "https://api.hel.fi/"

    def __init__(self):
        super().__init__(base_url=self.BASE_URL)

    def get_data(self, path: str, params: Optional[Dict[str, Any]] = None) -> Any:
        """
        Fetch data from a specific API path under api.hel.fi.

        For LinkedEvents (linkedevents/v1/event/), use 'start' and 'end' params for historical data.
        Example: params={"start": "2025-07-21", "end": "2025-07-28"}

        Args:
            path: Endpoint path (e.g., 'linkedevents/v1/event/')
            params: Query parameters
        """
        response = self._get(path, params=params)
        return response.json()
