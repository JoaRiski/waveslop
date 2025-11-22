from typing import Any, Dict, Optional

from waveslop.integrations.base import BaseClient


class PaikkatietohakemistoClient(BaseClient):
    """
    Client for Paikkatietohakemisto (Geospatial Catalog).
    Supports CSW requests.
    """

    # Based on integrations.md, verify base path. Typically /csw or similar.
    # Found via probe: https://www.paikkatietohakemisto.fi/geonetwork/srv/eng/csw
    BASE_URL = "https://www.paikkatietohakemisto.fi/geonetwork/srv/eng/"

    def __init__(self):
        super().__init__(base_url=self.BASE_URL)

    def get_capabilities(self) -> str:
        """
        Get CSW Capabilities.
        """
        params = {"service": "CSW", "request": "GetCapabilities"}
        # Endpoint might be 'geonetwork/srv/eng/csw' or just 'csw'.
        # integrations.md suggests "{catalog}/csw". I will try 'csw'.
        response = self._get("csw", params=params)
        return response.text

    def get_records(
        self, search_term: str, max_records: int = 10, start_position: int = 1
    ) -> str:
        """
        Get records (datasets/services).
        Returns XML string.
        """
        # Constructing a basic GetRecords request.
        # Often requires POST with XML payload for complex queries, but GET with constraint might work.
        # A simple text search using 'AnyText' constraint.

        params = {
            "service": "CSW",
            "version": "2.0.2",
            "request": "GetRecords",
            "typeNames": "csw:Record",
            "elementSetName": "full",
            "constraintLanguage": "CQL_TEXT",
            "constraint_language_version": "1.1.0",
            "constraint": f"AnyText LIKE '%{search_term}%'",
            "maxRecords": max_records,
            "startPosition": start_position,
        }

        response = self._get("csw", params=params)
        return response.text
