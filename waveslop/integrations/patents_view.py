from typing import Any, Dict, List, Optional

from waveslop.integrations.base import BaseClient


class PatentsViewClient(BaseClient):
    """
    Client for PatentsView API.
    """

    BASE_URL = "https://api.patentsview.org/"

    def __init__(self):
        super().__init__(base_url=self.BASE_URL)

    def query_patents(
        self,
        query: Dict[str, Any],
        fields: Optional[List[str]] = None,
        options: Optional[Dict[str, Any]] = None,
    ) -> Dict[str, Any]:
        """
        Query patents using JSON DSL.

        Args:
            query: The query JSON object (e.g. {"_text_any": {"patent_title": "cyanobacteria"}})
            fields: List of fields to return
            options: Query options (pagination, etc.)
        """
        payload = {"q": query}
        if fields:
            payload["f"] = fields
        if options:
            payload["o"] = options

        response = self._post("patents/query", json=payload)
        return response.json()
