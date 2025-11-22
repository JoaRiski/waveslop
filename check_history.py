import json
import logging
import sys
from typing import Any

logging.basicConfig(level=logging.INFO, format="%(message)s")
logger = logging.getLogger(__name__)

try:
    from waveslop.integrations.crossref import CrossrefClient
    from waveslop.integrations.europe_pmc import EuropePmcClient
    from waveslop.integrations.helsinki_api import HelsinkiApiClient
    from waveslop.integrations.jarviwiki import JarviwikiClient
    from waveslop.integrations.syke_cit_obs import SykeCitObsClient
except ImportError as e:
    logger.error(f"Import failed: {e}")
    sys.exit(1)


def check_europe_pmc_history():
    logger.info("--- Checking Europe PMC History (July 2025) ---")
    client = EuropePmcClient()
    # FIRST_PDATE:[2025-07-01 TO 2025-07-31]
    query = "cyanobacteria Baltic Sea AND FIRST_PDATE:[2025-07-01 TO 2025-07-31]"
    try:
        res = client.search(query, page_size=5)
        hit_count = res.get("hitCount", 0)
        items = res.get("resultList", {}).get("result", [])
        logger.info(f"Found {hit_count} publications in July 2025.")
        for item in items:
            logger.info(
                f" - {item.get('title', 'No Title')} ({item.get('firstPublicationDate', 'No Date')})"
            )
    except Exception as e:
        logger.error(f"Failed: {e}")


def check_crossref_history():
    logger.info("--- Checking Crossref History (July 2025) ---")
    client = CrossrefClient()
    # filter=from-pub-date:2025-07-01,until-pub-date:2025-07-31
    try:
        res = client.search_works(
            "cyanobacteria",
            filter="from-pub-date:2025-07-01,until-pub-date:2025-07-31",
            rows=5,
        )
        items = res.get("message", {}).get("items", [])
        logger.info(f"Found {len(items)} works in July 2025.")
        for item in items:
            date_parts = item.get("published", {}).get("date-parts", [[]])[0]
            logger.info(f" - {item.get('title', ['No Title'])[0]} ({date_parts})")
    except Exception as e:
        logger.error(f"Failed: {e}")


def check_jarviwiki_history():
    logger.info("--- Checking Järviwiki History (July 2025) ---")
    client = JarviwikiClient()
    # Get revision of "Sinilevätilanne" from late July 2025
    # rvstart=2025-07-31T23:59:59Z, rvdir=older (default is older if start is later than end, but let's specify limit)
    # Actually if we want the state AT July 2025, we start there and go back 1 revision.
    try:
        res = client.get_page_content(
            "Sinilevätilanne", rvstart="2025-07-31T23:59:59Z", rvlimit=1
        )
        pages = res.get("query", {}).get("pages", {})
        for page_id, page_data in pages.items():
            revisions = page_data.get("revisions", [])
            if revisions:
                rev = revisions[0]
                logger.info(
                    f"Found revision from {rev.get('timestamp')} by {rev.get('user')}."
                )
            else:
                logger.warning("No revisions found for that date.")
    except Exception as e:
        logger.error(f"Failed: {e}")


def check_helsinki_history():
    logger.info("--- Checking Helsinki LinkedEvents History (July 2025) ---")
    client = HelsinkiApiClient()
    try:
        # Events starting in that week
        res = client.get_data(
            "linkedevents/v1/event/",
            params={
                "text": "luonto",
                "start": "2025-07-21",
                "end": "2025-07-28",
                "page_size": 5,
            },
        )
        meta = res.get("meta", {})
        count = meta.get("count", 0)
        data = res.get("data", [])
        logger.info(f"Found {count} events in July 2025.")
        for event in data:
            start_time = event.get("start_time")
            name = event.get("name", {}).get("fi", "No Name")
            logger.info(f" - {name} ({start_time})")
    except Exception as e:
        logger.error(f"Failed: {e}")


def check_syke_cit_obs_history():
    logger.info("--- Verifying SYKE CitObs History (July 2025) ---")
    # Already verified in fetch_data, but running a quick check
    client = SykeCitObsClient()
    try:
        # Getting service code first
        services = client.get_services()
        algae_service = next(
            (s for s in services if "levä" in s.get("service_name", "").lower()), None
        )
        if algae_service:
            code = algae_service["service_code"]
            reqs = client.get_requests(
                service_code=code,
                start_date="2025-07-21T00:00:00Z",
                end_date="2025-07-22T00:00:00Z",
                limit=1,
            )
            logger.info(f"Fetched {len(reqs)} observations for one day in July.")
    except Exception as e:
        logger.error(f"Failed: {e}")


if __name__ == "__main__":
    check_europe_pmc_history()
    check_crossref_history()
    check_jarviwiki_history()
    check_helsinki_history()
    check_syke_cit_obs_history()
