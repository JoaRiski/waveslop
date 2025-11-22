import json
import logging
import os
from typing import Any, Dict, List

# Configure logging
logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

# Ensure data directory exists
DATA_DIR = os.path.join(os.path.dirname(__file__), "data")
os.makedirs(DATA_DIR, exist_ok=True)


def save_json(filename: str, data: Any):
    filepath = os.path.join(DATA_DIR, filename)
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    logger.info(f"Saved data to {filepath}")


# Imports
try:
    from waveslop.integrations.crossref import CrossrefClient
    from waveslop.integrations.europe_pmc import EuropePmcClient
    from waveslop.integrations.helsinki_api import HelsinkiApiClient
    from waveslop.integrations.jarviwiki import JarviwikiClient
    from waveslop.integrations.paikkatietohakemisto import PaikkatietohakemistoClient
    from waveslop.integrations.syke_cit_obs import SykeCitObsClient
except ImportError as e:
    logger.error(f"Import failed: {e}")
    exit(1)


def fetch_syke_cit_obs():
    logger.info("--- Fetching SYKE Citizen Observations (July 2025) ---")
    client = SykeCitObsClient()
    try:
        services = client.get_services()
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
            logger.info(
                f"Found algae service: {algae_service['service_name']} ({code})"
            )

            # Fetch requests for the full month of July 2025
            start_date = "2025-07-01T00:00:00Z"
            end_date = "2025-07-31T23:59:59Z"

            reqs = client.get_requests(
                service_code=code, start_date=start_date, end_date=end_date
            )
            logger.info(f"Fetched {len(reqs)} observations.")
            save_json("syke_observations_july_2025.json", reqs)
        else:
            logger.warning("Algae service not found.")
    except Exception as e:
        logger.error(f"Error fetching SYKE CitObs: {e}")


def fetch_europe_pmc():
    logger.info("--- Fetching Europe PMC (July 2025) ---")
    client = EuropePmcClient()
    try:
        # Search for papers published in July 2025
        # using FIRST_PDATE:[2025-07-01 TO 2025-07-31]
        query = "cyanobacteria AND FIRST_PDATE:[2025-07-01 TO 2025-07-31]"

        res = client.search(query, page_size=20)
        hit_count = res.get("hitCount", 0)
        logger.info(f"Found {hit_count} publications. Saving top 20.")
        save_json("europe_pmc_cyanobacteria.json", res)
    except Exception as e:
        logger.error(f"Error fetching Europe PMC: {e}")


def fetch_crossref():
    logger.info("--- Fetching Crossref (July 2025) ---")
    client = CrossrefClient()
    try:
        # Filter for works published in July 2025
        query = "cyanobacteria"
        filters = {"from-pub-date": "2025-07-01", "until-pub-date": "2025-07-31"}
        # CrossrefClient helper method handles 'filter' param construction if we pass it as kwargs,
        # but looking at the client code:
        # search_works(query, rows, **kwargs) -> updates params with kwargs.
        # The client doc says: Example: filter="from-pub-date:2025-07-01,until-pub-date:2025-07-31"
        # So I should pass 'filter' as a string.

        filter_str = "from-pub-date:2025-07-01,until-pub-date:2025-07-31"

        res = client.search_works(query, rows=20, filter=filter_str)
        items = res.get("message", {}).get("items", [])
        logger.info(f"Found {len(items)} works.")
        save_json("crossref_cyanobacteria.json", res)
    except Exception as e:
        logger.error(f"Error fetching Crossref: {e}")


def fetch_jarviwiki():
    logger.info("--- Fetching Järviwiki (July 2025) ---")
    client = JarviwikiClient()
    try:
        # Search for pages (generic search, no date filter available for list=search)
        term = "Sinilevä"
        res = client.search(term)
        save_json("jarviwiki_search_sinileva.json", res)

        # Fetch content of "Sinilevätilanne" from July 2025
        # Using rvstart to get the revision active at the end of July 2025
        page_title = "Sinilevätilanne"
        # rvstart: fetch revision starting from this timestamp (looking backwards if rvdir is older,
        # but default direction is older. Wait, MediaWiki default sort is usually 'older' (newest first)?
        # If I want the revision closest to 2025-07-31, I set rvstart=2025-07-31... and limit=1.

        rvstart = "2025-07-31T23:59:59Z"
        content = client.get_page_content(page_title, rvstart=rvstart, rvlimit=1)

        # Check if we got a revision
        pages = content.get("query", {}).get("pages", {})
        for pid, pdata in pages.items():
            if "revisions" in pdata:
                rev_ts = pdata["revisions"][0].get("timestamp")
                logger.info(f"Fetched 'Sinilevätilanne' revision from {rev_ts}")
            else:
                logger.warning(
                    "No revisions found for 'Sinilevätilanne' in that period."
                )

        save_json("jarviwiki_page_sinilevatilanne.json", content)
        logger.info("Fetched Järviwiki data.")
    except Exception as e:
        logger.error(f"Error fetching Järviwiki: {e}")


def fetch_helsinki_api():
    logger.info("--- Fetching Helsinki API (LinkedEvents July 2025) ---")
    client = HelsinkiApiClient()
    try:
        # Search for events in July 2025
        # Using start and end params
        start_date = "2025-07-01"
        end_date = "2025-07-31"

        res = client.get_data(
            "linkedevents/v1/event/",
            params={
                "text": "luonto",
                "page_size": 10,
                "start": start_date,
                "end": end_date,
            },
        )

        meta = res.get("meta", {})
        count = meta.get("count", 0)
        logger.info(f"Found {count} events in Helsinki (LinkedEvents). Saving top 10.")
        save_json("helsinki_linkedevents_luonto.json", res)
    except Exception as e:
        logger.error(f"Error fetching Helsinki API: {e}")


def fetch_paikkatietohakemisto():
    logger.info("--- Fetching Paikkatietohakemisto ---")
    client = PaikkatietohakemistoClient()
    try:
        # Search for "sinilevä" records
        xml_res = client.get_records("sinilevä", max_records=10)
        # It returns XML string, let's save it as text/xml but I'll put it in a structure for JSON or just write raw
        # The requirement is to store data. JSON is preferred but if it's XML...
        # I'll wrap it in a JSON for consistency or just write to .xml

        xml_filepath = os.path.join(DATA_DIR, "paikkatietohakemisto_sinileva.xml")
        with open(xml_filepath, "w", encoding="utf-8") as f:
            f.write(xml_res)
        logger.info(f"Saved XML data to {xml_filepath}")

    except Exception as e:
        logger.error(f"Error fetching Paikkatietohakemisto: {e}")


if __name__ == "__main__":
    fetch_syke_cit_obs()
    fetch_europe_pmc()
    fetch_crossref()
    fetch_jarviwiki()
    fetch_helsinki_api()
    fetch_paikkatietohakemisto()
