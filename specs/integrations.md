Integrations Catalog and Developer Notes

This document inventories all data sources and integration opportunities mentioned in `specs/challenge.md`, and provides developer-oriented guidance for building API clients. For each source, we note whether an official API is known, the expected protocol, authentication, and caveats. Where exact endpoints are uncertain, we provide verification steps and safe assumptions based on widely adopted standards (e.g., Open311, OGC WMS/WFS, MediaWiki).

Date: 2025-11-22

Summary Table

| Name | Category | Primary URL | API/Protocol | Auth | Status & Notes |
|---|---|---|---|---|---|
| BlueInvest | Startup/Investor Discovery | https://blueinvest-community.ec.europa.eu/ | Website; possible datasets via data.europa.eu | Likely none/public web | No confirmed public JSON API. Treat as web source; check for sitemap/robots and terms before scraping. |
| HubAzul | Startup/Investor Discovery | https://hubazul.pt/ (example) | Website | None/public web | No confirmed API. Verify site structure; consider manual curation or partner access. |
| Dealroom | Startup/Investor Discovery | https://dealroom.co/ | Commercial REST/GraphQL (paid) | API key/Token | API available to paying customers. Do not scrape; contact Dealroom for access. |
| EU Blue Economy Reports | Reports/Datasets | https://data.europa.eu/ (search) | Static files, DCAT, CKAN-like | None | Download reports and datasets; may have DCAT/CSV; no transactional API. |
| SYKE CitObs (Kansalaishavainnot) | Cyanobacteria Observations | https://rajapinnat.ymparisto.fi/api/kansalaishavainnot/1.0/ | Open311 v2-style JSON | Possibly none; IP throttling | Official JSON API. Sample given in challenge. Supports filters (service_code, time, bbox). |
| Helsinki Region Municipal APIs | Municipal Cyanobacteria | https://api.hel.fi/ | REST/JSON (various) | None or API key per service | Multiple city APIs. Cyanobacteria endpoints not confirmed; verify per service. |
| SYKE Geoserver (Satellite interpretations) | Satellite-derived Blooms | https://rajapinnat.ymparisto.fi/geoserver/ | OGC WMS/WFS/WMTS | None | Use GetCapabilities, GetMap, GetFeature, time dimensions where available. |
| Vesi.fi Cyanobacteria Bulletin Archive | Historical Weekly Bulletins | https://www.vesi.fi/ | Website pages; RSS possible | None | No documented API. Treat as web pages; consider curated extraction with consent. |
| Vesi.fi Karttapalvelu | Map Viewer (Current Situation) | https://www.vesi.fi/karttapalvelu/ | Frontend consuming WMS/WFS/tiles | None | Underlying layers often from SYKE OGC services. Inspect network calls. |
| Järviwiki Sinilevätilanne | Map/Status Page | https://www.jarviwiki.fi/wiki/Sinilevätilanne | MediaWiki API; page parsing | None | MediaWiki JSON API available; page-specific data may require parsing templates. |
| Järvi–Meriwiki Sinileväarkisto | Archive | https://www.jarviwiki.fi/ | MediaWiki API; custom pages | None | Use MediaWiki API for page/query; verify archive structure. |
| SYKE Open Spatial Data Interfaces | Open Spatial Data | https://rajapinnat.ymparisto.fi/ | OGC WMS/WFS/WCS; Atom feeds | None | Explore catalog and capabilities to discover layers. |
| Paikkatietohakemisto (Geospatial Catalog) | Geospatial Catalog | https://www.paikkatietohakemisto.fi/ | CSW, DCAT | None | Catalog for datasets and services; search and retrieve service endpoints. |
| Optional: News feeds | News | Various (e.g., media sites) | RSS/Atom | None | Use RSS aggregators; ensure terms allow use. |
| Optional: Research publications | Publications | https://api.crossref.org/, https://europepmc.org/ | REST/JSON | None | Standard scholarly APIs for literature context. |
| Optional: Patent databases | Patents | https://api.patentsview.org/ (US) | REST/JSON | None | Use where relevant to market mapping. |

Notes:
- Do not scrape sites that prohibit automated access; always review robots.txt and terms, and prefer official APIs.
- Many Finnish government spatial datasets are exposed via OGC services under `rajapinnat.ymparisto.fi`. Use discovery endpoints rather than hardcoding layer names.

BlueInvest

- URL: https://blueinvest-community.ec.europa.eu/
- API availability: Not publicly documented.
- Suggested integration path:
  - Manual dataset export if available (CSV/XLS on site).
  - Check if the site links to data.europa.eu datasets; if so, use DCAT JSON or CKAN APIs.
  - If programmatic access is required, request an official API or partnership.
- Developer notes:
  - Avoid scraping authenticated pages.
  - If permitted, basic sitemap crawl for company profiles can be implemented with politeness and caching. Verify legal basis.

HubAzul

- URL: Likely https://hubazul.pt/ (Portuguese Blue Hub). The challenge references “HubAzul” without a URL.
- API availability: Unknown.
- Suggested integration path:
  - Visit the website and look for “API”, “Developers”, or “Open Data”.
  - If no API, contact maintainers for bulk data.
- Developer notes:
  - Treat as optional enrichment source until API or export is confirmed.

Dealroom

- URL: https://dealroom.co/
- API availability: Yes, for customers (REST/GraphQL). Documentation behind login.
- Auth: API key/Bearer token.
- Suggested integration path:
  - If your organization has a Dealroom subscription, request API credentials.
  - Use official SDKs if provided; otherwise, implement token-based client with retries and backoff.
- Developer notes: Do not scrape Dealroom; it violates terms.

EU Blue Economy Reports

- URLs: Reports portal and datasets often mirrored on https://data.europa.eu/
- API availability: DCAT feeds, some CKAN-like JSON on specific portals.
- Suggested integration path:
  - Discover datasets via data.europa.eu search API (verify endpoint in docs).
  - Download CSV/XLS/PDF for offline processing.
- Developer notes: Treat as static datasets; schedule periodic re-checks.

SYKE CitObs (Kansalaishavainnot – Citizen and Expert Observations)

- Base URL: https://rajapinnat.ymparisto.fi/api/kansalaishavainnot/1.0/
- Protocol: Open311-inspired REST/JSON.
- Auth: None typical; respect rate limits/IP throttling if present.
- Challenge example:
  - GET https://rajapinnat.ymparisto.fi/api/kansalaishavainnot/1.0/requests.json?service_code=algaebloom_service_code_201808151546171&extension=true
- Common endpoints (Open311 v2 patterns; verify with docs):
  - GET /services.json – list services; find the algae bloom service_code.
  - GET /requests.json – query requests/observations. Query params typically include service_code, status, start_date/end_date (ISO8601), lat/long/radius or bbox, pagination, extension=true.
  - GET /requests/{id}.json – fetch a single observation by ID.
- Developer considerations:
  - Implement pagination and retries (HTTP 429/5xx).
  - Timestamps likely UTC ISO8601; handle extended attributes dynamically.
- Minimal client example (Python):
  - import requests; requests.get(f"https://rajapinnat.ymparisto.fi/api/kansalaishavainnot/1.0/requests.json", params={"service_code":"algaebloom_service_code_201808151546171","extension":"true"})

Municipal Cyanobacteria APIs (Helsinki region)

- Root: https://api.hel.fi/
- API availability: Multiple open APIs; cyanobacteria-specific endpoints are not confirmed.
- Suggested integration path:
  - Search the Helsinki open APIs catalogue for environment/water quality/cyanobacteria datasets.
  - Some hel.fi APIs use pagination with limit/offset and return next links.
- Developer notes: Implement generic REST client with configurable base path, params, pagination.

SYKE Geoserver (Satellite-derived bloom interpretations)

- Endpoint root: https://rajapinnat.ymparisto.fi/geoserver/
- Protocols: OGC WMS/WFS/WMTS; possibly WCS.
- Discovery:
  - GET {root}/ows?service=WMS&request=GetCapabilities
  - GET {root}/ows?service=WFS&request=GetCapabilities
- Usage examples:
  - WMS GetCapabilities: GET https://rajapinnat.ymparisto.fi/geoserver/ows?service=WMS&request=GetCapabilities
  - WMS GetMap (PNG): GET ...&request=GetMap&layers={workspace}:{layer}&crs=EPSG:3857&bbox=...&width=1024&height=768&format=image/png&transparent=true
  - WFS GetFeature (GeoJSON): GET ...?service=WFS&version=2.0.0&request=GetFeature&typeNames={workspace}:{layer}&outputFormat=application/json&cql_filter=...
- Developer notes: Read capabilities to get layer names, CRS, and TIME support; use server-side filters (CQL).

Vesi.fi Cyanobacteria Bulletin Archive

- URL: https://www.vesi.fi/
- API availability: Not documented; likely HTML pages and PDFs.
- Suggested integration path:
  - Prefer RSS/Atom if available; otherwise, curated scraping with consent.
- Developer notes: Handle Finnish text; store bulletin date, region, summary; link to original.

Vesi.fi Karttapalvelu (Map Service)

- URL: https://www.vesi.fi/karttapalvelu/?shortlink=32946&theme=levatilanne
- API availability: Viewer consumes OGC services and/or vector tiles.
- Suggested integration path: Inspect network panel to identify underlying service URLs and use them directly.
- Developer notes: Use source services; do not scrape rendered tiles.

Järviwiki Sinilevätilanne

- Page: https://www.jarviwiki.fi/wiki/Sinilevätilanne
- Platform: MediaWiki
- API availability: Yes (MediaWiki API)
- Common endpoints:
  - https://www.jarviwiki.fi/w/api.php?action=query&prop=revisions&titles=Sinilevätilanne&rvprop=content&format=json
  - https://www.jarviwiki.fi/w/api.php?action=query&list=search&srsearch=Sinilevä&format=json
- Developer notes: Content uses templates; parse wikitext or use action=parse; respect maxlag and throttle.

Järvi–Meriwiki Sinileväarkisto

- Platform: MediaWiki
- API availability: MediaWiki API as above.
- Suggested integration path: Identify archive pages and query via API; if tables, use action=parse to extract rows.

SYKE Open Spatial Data Interfaces (General)

- Portal: https://rajapinnat.ymparisto.fi/
- Protocols: OGC WMS/WFS/WMTS/WCS; sometimes Atom feeds.
- Suggested integration path: Cache capabilities; maintain registry of relevant layers.

Paikkatietohakemisto (Geospatial Catalog)

- URL: https://www.paikkatietohakemisto.fi/
- Purpose: Discover Finnish geospatial datasets/services.
- API availability: CSW; possibly DCAT/JSON exports.
- Suggested integration path:
  - GET {catalog}/csw?service=CSW&request=GetCapabilities (verify base path)
  - Use GetRecords with filters for “cyanobacteria”/“sinilevä”.

Optional: News Feeds

- Protocols: RSS/Atom
- Suggested integration path: Ingest feeds from agencies and marine news portals; normalize and deduplicate.

Optional: Research Publications

- APIs: Crossref (https://api.crossref.org/), Europe PMC (https://www.ebi.ac.uk/europepmc/webservices/rest/)
- Usage: GET works/search endpoints with appropriate query; parse JSON.

Optional: Patent Databases

- API: PatentsView (US) https://api.patentsview.org/
- Usage: POST https://api.patentsview.org/patents/query with JSON filters.

Implementation Checklist

- Confirm API existence and terms of use for each source.
- Implement typed clients with base URL, auth, retries/backoff, pagination, and schema validation.
- Add logging/tracing and caching (ETag/If-None-Match) where supported.
- Normalize spatial references (EPSG:4326 vs 3857) and timestamps (UTC ISO8601).
- De-duplicate observations by spatial-temporal proximity and source precedence.

Verification Steps (before coding against production)

1) SYKE CitObs: Call /services.json, locate algae bloom service_code; test /requests.json with date window.
2) SYKE Geoserver: Fetch WMS/WFS capabilities; identify cyanobacteria/satellite layers and TIME support.
3) Helsinki municipal APIs: Search api.hel.fi for environment/water/cyanobacteria datasets; confirm endpoints and pagination.
4) Vesi.fi: Look for RSS; if none, request permission and a fixed structure for ingestion.
5) Järviwiki: Use MediaWiki API to fetch and parse Sinilevä pages.
6) Paikkatietohakemisto: Query for cyanobacteria-related services and record endpoints.

Legal and Ethical Notes

- Comply with terms of use; prefer official APIs over scraping.
- Respect rate limits and privacy; anonymize citizen data if needed.
- Attribute data sources per their licenses.
