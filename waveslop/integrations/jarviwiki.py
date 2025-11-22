from typing import Any, Dict, Optional

from waveslop.integrations.base import BaseClient


class JarviwikiClient(BaseClient):
    """
    Client for Järviwiki and Järvi-Meriwiki (MediaWiki API).
    """

    BASE_URL = "https://www.jarviwiki.fi/w/api.php"

    def __init__(self):
        super().__init__(base_url=self.BASE_URL)
        # The base URL includes api.php, so we need to adjust how _get constructs the URL
        # Since BaseClient assumes base_url + endpoint, we can set base_url to 'https://www.jarviwiki.fi/w'
        # and pass 'api.php' as endpoint, OR override methods.
        # Let's override init to set the correct base for the helper, but MediaWiki usually has one endpoint.
        self.base_url = "https://www.jarviwiki.fi/w"

    def query(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """
        Generic MediaWiki query.
        """
        default_params = {"action": "query", "format": "json"}
        default_params.update(params)
        response = self._get("api.php", params=default_params)
        return response.json()

    def get_page_content(self, title: str, **kwargs) -> Dict[str, Any]:
        """
        Get content of a specific page.
        Can pass additional params like rvstart, rvend, rvlimit.
        """
        # Default props; if kwargs has rvprop, it will override this update,
        # but usually we want content + meta.
        params = {
            "prop": "revisions",
            "titles": title,
            "rvprop": "content|timestamp|user|ids",
        }
        params.update(kwargs)
        return self.query(params)

    def search(self, search_term: str) -> Dict[str, Any]:
        """
        Search for pages.
        """
        params = {"list": "search", "srsearch": search_term}
        return self.query(params)

    def parse(self, page: str) -> Dict[str, Any]:
        """
        Parse a page (useful for getting HTML from wikitext).
        """
        params = {"action": "parse", "page": page, "format": "json"}
        response = self._get("api.php", params=params)
        return response.json()
