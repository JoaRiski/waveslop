from typing import Any, Dict, Optional, Union

from waveslop.integrations.base import BaseClient


class SykeGeoserverClient(BaseClient):
    """
    Client for SYKE Geoserver (Satellite interpretations, Open Spatial Data).
    Supports WMS and WFS requests.

    NOTE: The endpoint `https://rajapinnat.ymparisto.fi/geoserver/` is currently returning 404.
    Verification of the correct Geoserver URL is pending.
    Probing common paths (ows, wms, api/geoserver) failed (Nov 2025).
    """

    BASE_URL = "https://rajapinnat.ymparisto.fi/geoserver/"

    def __init__(self):
        super().__init__(base_url=self.BASE_URL)

    def get_capabilities(self, service: str = "WMS") -> str:
        """
        Get capabilities XML for WMS or WFS.
        """
        params = {"service": service, "request": "GetCapabilities"}
        response = self._get("ows", params=params)
        return response.text

    def get_map(
        self,
        layers: str,
        bbox: str,
        width: int = 1024,
        height: int = 768,
        crs: str = "EPSG:3857",
        format: str = "image/png",
        **kwargs
    ) -> bytes:
        """
        Perform WMS GetMap request. Returns image bytes.
        """
        params = {
            "service": "WMS",
            "request": "GetMap",
            "layers": layers,
            "bbox": bbox,
            "width": width,
            "height": height,
            "crs": crs,
            "format": format,
            "transparent": "true",
        }
        params.update(kwargs)
        response = self._get("ows", params=params)
        return response.content

    def get_feature(
        self,
        type_names: str,
        output_format: str = "application/json",
        cql_filter: Optional[str] = None,
        **kwargs
    ) -> Union[Dict[str, Any], str]:
        """
        Perform WFS GetFeature request. Returns JSON (if output_format is json) or text.
        """
        params = {
            "service": "WFS",
            "version": "2.0.0",
            "request": "GetFeature",
            "typeNames": type_names,
            "outputFormat": output_format,
        }
        if cql_filter:
            params["cql_filter"] = cql_filter

        params.update(kwargs)
        response = self._get("ows", params=params)

        if "json" in output_format:
            return response.json()
        return response.text
