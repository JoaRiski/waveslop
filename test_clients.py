import logging
import sys
from typing import Any

import requests

# Configure logging
logging.basicConfig(level=logging.INFO, format="%(message)s")
logger = logging.getLogger(__name__)

# Imports
try:
    from waveslop.integrations.crossref import CrossrefClient
    from waveslop.integrations.europe_pmc import EuropePmcClient
    from waveslop.integrations.helsinki_api import HelsinkiApiClient
    from waveslop.integrations.jarviwiki import JarviwikiClient
    from waveslop.integrations.paikkatietohakemisto import PaikkatietohakemistoClient
    from waveslop.integrations.patents_view import PatentsViewClient
    from waveslop.integrations.syke_cit_obs import SykeCitObsClient
    from waveslop.integrations.syke_geoserver import SykeGeoserverClient
except ImportError as e:
    logger.error(f"Import failed: {e}")
    sys.exit(1)


def test_patents_view():
    logger.info("--- Testing PatentsViewClient ---")
    client = PatentsViewClient()
    query = {"_text_any": {"patent_title": "cyanobacteria"}}
    try:
        res = client.query_patents(query=query, options={"per_page": 1})
        count = res.get("total_patent_count", "Unknown")
        logger.info(f"SUCCESS. Found {count} patents.")
    except requests.exceptions.HTTPError as e:
        if e.response.status_code == 410:
            logger.warning(
                f"KNOWN ISSUE: API Endpoint Gone (410). The PatentsView API URL has changed or is deprecated."
            )
        elif e.response.status_code == 403:
            logger.warning(
                f"KNOWN ISSUE: Access Denied (403). API Key might be required."
            )
        else:
            logger.error(f"FAILURE: {e}")
    except Exception as e:
        logger.error(f"FAILURE: {e}")


def test_europe_pmc():
    logger.info("--- Testing EuropePmcClient ---")
    client = EuropePmcClient()
    try:
        res = client.search("cyanobacteria", page_size=1)
        hit_count = res.get("hitCount", "Unknown")
        logger.info(f"SUCCESS. Found {hit_count} publications.")
    except Exception as e:
        logger.error(f"FAILURE: {e}")


def test_crossref():
    logger.info("--- Testing CrossrefClient ---")
    client = CrossrefClient()
    try:
        res = client.search_works("cyanobacteria", rows=1)
        items = res.get("message", {}).get("items", [])
        logger.info(f"SUCCESS. Found {len(items)} items in response.")
    except Exception as e:
        logger.error(f"FAILURE: {e}")


def test_jarviwiki():
    logger.info("--- Testing JarviwikiClient ---")
    client = JarviwikiClient()
    try:
        res = client.search("Sinilevä")
        search_results = res.get("query", {}).get("search", [])
        logger.info(f"SUCCESS. Found {len(search_results)} pages.")
    except Exception as e:
        logger.error(f"FAILURE: {e}")


def test_helsinki_api():
    logger.info("--- Testing HelsinkiApiClient ---")
    client = HelsinkiApiClient()
    try:
        # Trying a known stable endpoint: Linked Events
        res = client.get_data(
            "linkedevents/v1/event/", params={"text": "cyanobacteria", "page_size": 1}
        )
        meta = res.get("meta", {})
        count = meta.get("count", "Unknown")
        logger.info(f"SUCCESS. LinkedEvents query returned count: {count}")
    except Exception as e:
        logger.error(f"FAILURE: {e}")


def test_syke_cit_obs():
    logger.info("--- Testing SykeCitObsClient ---")
    client = SykeCitObsClient()
    try:
        services = client.get_services()
        logger.info(f"Fetched {len(services)} services.")

        # Find algae bloom service
        algae_service = next(
            (
                s
                for s in services
                if "levä" in s.get("service_name", "").lower()
                or "algae" in s.get("service_name", "").lower()
            ),
            None,
        )

        if algae_service:
            code = algae_service["service_code"]
            logger.info(f"Found algae service code: {code}")
            reqs = client.get_requests(
                service_code=code,
                start_date="2023-06-01T00:00:00Z",
                end_date="2023-08-01T00:00:00Z",
                limit=5,
            )
            logger.info(f"SUCCESS. Fetched {len(reqs)} requests from summer 2023.")
        else:
            logger.warning("Could not find algae service code to test requests.")
            logger.info("SUCCESS (Services fetched).")

    except Exception as e:
        logger.error(f"FAILURE: {e}")


def test_paikkatietohakemisto():
    logger.info("--- Testing PaikkatietohakemistoClient ---")
    client = PaikkatietohakemistoClient()
    try:
        # Test Capabilities
        caps = client.get_capabilities()
        if len(caps) > 100:
            logger.info("SUCCESS. Capabilities XML fetched.")
        else:
            logger.error("FAILURE. Capabilities response too short.")
    except Exception as e:
        logger.error(f"FAILURE: {e}")


def test_syke_geoserver():
    logger.info("--- Testing SykeGeoserverClient ---")
    client = SykeGeoserverClient()
    try:
        caps = client.get_capabilities("WMS")
        if len(caps) > 100:
            logger.info("SUCCESS. WMS Capabilities XML fetched.")
        else:
            logger.error("FAILURE. Capabilities response too short.")
    except requests.exceptions.HTTPError as e:
        if e.response.status_code == 404:
            logger.warning(
                f"KNOWN ISSUE: Service Not Found (404). The Geoserver endpoint '{client.BASE_URL}' appears to be incorrect or down."
            )
        else:
            logger.error(f"FAILURE: {e}")
    except Exception as e:
        logger.error(f"FAILURE: {e}")


if __name__ == "__main__":
    test_patents_view()
    test_europe_pmc()
    test_crossref()
    test_jarviwiki()
    test_helsinki_api()
    test_syke_cit_obs()
    test_paikkatietohakemisto()
    test_syke_geoserver()
