import logging
import xml.etree.ElementTree as ET

from waveslop.integrations.paikkatietohakemisto import PaikkatietohakemistoClient

logging.basicConfig(level=logging.INFO, format="%(message)s")
logger = logging.getLogger(__name__)


def search_for_wms():
    client = PaikkatietohakemistoClient()
    logger.info("Searching Paikkatietohakemisto for 'SYKE WMS'...")
    # Searching for 'SYKE' and 'WMS'
    # The client has a simple 'search_term'
    try:
        # Try "Geoserver"
        res_xml = client.get_records("Geoserver", max_records=20)

        if "http" in res_xml:
            import re

            urls = re.findall(r'https?://[^\s<>"]+', res_xml)
            wms_candidates = [u for u in urls if "geoserver" in u.lower()]
            unique_urls = set(wms_candidates)

            logger.info(f"Found {len(unique_urls)} unique Geoserver URL candidates:")
            for u in unique_urls:
                logger.info(f" - {u}")
        else:
            logger.info("No URL matches found.")

    except Exception as e:
        logger.error(f"Error: {e}")


if __name__ == "__main__":
    search_for_wms()
