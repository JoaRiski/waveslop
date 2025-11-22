from typing import Any, Dict, List, Optional

from waveslop.integrations.base import BaseClient


class SykeCitObsClient(BaseClient):
    """
    Client for SYKE Citizen Observations (Kansalaishavainnot) Open311 API.

    Documentation reference: https://rajapinnat.ymparisto.fi/api/kansalaishavainnot/1.0/
    """

    BASE_URL = "https://rajapinnat.ymparisto.fi/api/kansalaishavainnot/1.0/"

    def __init__(self):
        super().__init__(base_url=self.BASE_URL)

    def get_services(self) -> List[Dict[str, Any]]:
        """
        Fetch list of available services to find service_codes (e.g. for algae blooms).
        """
        response = self._get("services.json")
        return response.json()

    def get_requests(
        self,
        service_code: Optional[str] = None,
        start_date: Optional[str] = None,
        end_date: Optional[str] = None,
        status: Optional[str] = None,
        extension: bool = True,
        **kwargs,
    ) -> List[Dict[str, Any]]:
        """
        Query observations/requests.

        Args:
            service_code: The service code (e.g. 'algaebloom_service_code_201808151546171')
            start_date: ISO8601 date string
            end_date: ISO8601 date string
            status: e.g. 'open', 'closed'
            extension: Include extended attributes (default True)
            **kwargs: Additional Open311 parameters (lat, long, radius, etc.)
        """
        params = {
            "service_code": service_code,
            "start_date": start_date,
            "end_date": end_date,
            "status": status,
            "extension": "true" if extension else "false",
        }
        # Remove None values
        params = {k: v for k, v in params.items() if v is not None}
        params.update(kwargs)

        response = self._get("requests.json", params=params)
        return response.json()

    def get_request_by_id(self, request_id: str) -> Dict[str, Any]:
        """
        Fetch a single request by ID.
        """
        response = self._get(f"requests/{request_id}.json")
        return response.json()
