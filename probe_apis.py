import logging

import requests

logging.basicConfig(level=logging.INFO, format="%(message)s")
logger = logging.getLogger(__name__)


def probe_syke_geoserver():
    logger.info("--- Probing SYKE Geoserver ---")
    urls = [
        "https://rajapinnat.ymparisto.fi/geoserver/ows?service=WMS&request=GetCapabilities",
        "https://rajapinnat.ymparisto.fi/geoserver/wms?service=WMS&request=GetCapabilities",
        "https://paikkatieto.ymparisto.fi/geoserver/ows?service=WMS&request=GetCapabilities",
        "https://paikkatieto.ymparisto.fi/geoserver/wms?service=WMS&request=GetCapabilities",
        "https://rajapinnat.ymparisto.fi/api/geoserver/ows?service=WMS&request=GetCapabilities",
    ]

    for url in urls:
        try:
            logger.info(f"Trying {url}...")
            res = requests.get(url, timeout=10)
            logger.info(f"Status: {res.status_code}")
            if res.status_code == 200 and "xml" in res.headers.get("Content-Type", ""):
                logger.info("SUCCESS! Found WMS Capabilities.")
                if "Time" in res.text or "Dimension" in res.text:
                    logger.info("Found Time dimension indications in capabilities.")
                break
        except Exception as e:
            logger.info(f"Error: {e}")


def probe_patents_view():
    logger.info("--- Probing PatentsView ---")
    # Old API
    old_url = "https://api.patentsview.org/patents/query"
    try:
        logger.info(f"Checking old API: {old_url}")
        res = requests.post(
            old_url, json={"q": {"_gte": {"patent_date": "2025-01-01"}}}, timeout=10
        )
        logger.info(f"Old API Status: {res.status_code}")
    except Exception as e:
        logger.info(f"Old API Error: {e}")

    # New API
    new_url = "https://search.patentsview.org/api/v1/patent/"
    try:
        logger.info(f"Checking new API: {new_url}")
        # Minimal query
        res = requests.get(
            new_url, params={"q": '{"patent_title":"cyanobacteria"}'}, timeout=10
        )
        logger.info(f"New API Status: {res.status_code}")
        logger.info(f"Response: {res.text[:200]}")
    except Exception as e:
        logger.info(f"New API Error: {e}")


if __name__ == "__main__":
    probe_syke_geoserver()
    probe_patents_view()
