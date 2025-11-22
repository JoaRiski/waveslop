import json
import logging
import os
from datetime import datetime, timedelta

import h3
import pandas as pd

logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

DATA_DIR = os.path.join(os.path.dirname(__file__), "data")
OUTPUT_FILE = os.path.join(DATA_DIR, "processed_cyano_events.json")


def load_json(filename):
    path = os.path.join(DATA_DIR, filename)
    if not os.path.exists(path):
        logger.warning(f"File not found: {path}")
        return None
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def process_syke_data():
    raw_data = load_json("syke_observations_july_2025.json")
    if not raw_data:
        return []

    observations = []
    for entry in raw_data:
        # Extract relevant fields
        # Timestamp: requested_datetime usually holds the observation time
        ts_str = entry.get("requested_datetime") or entry.get("saved_datetime")
        if not ts_str:
            continue

        # Parse Bloom Index
        attrs = entry.get("attributes", {})
        # Key for bloom index found in previous inspection
        bloom_key = "algaebloom_singlevaluelist_201808151546174"
        bloom_val = attrs.get(bloom_key)

        bloom_index = 0
        if bloom_val:
            try:
                bloom_index = int(bloom_val)
            except ValueError:
                pass

        # Description
        desc = attrs.get("additionalinfo") or entry.get("description") or ""

        # Lat/Lon
        try:
            lat = float(entry.get("lat"))
            lon = float(entry.get("long"))
        except (ValueError, TypeError):
            continue

        obs = {
            "id": entry.get("service_request_id"),
            "timestamp": ts_str,
            "lat": lat,
            "lon": lon,
            "bloom_index": bloom_index,
            "description": desc,
            "source": "SYKE CitObs",
        }
        observations.append(obs)

    df = pd.DataFrame(observations)
    df["timestamp"] = pd.to_datetime(df["timestamp"], utc=True)
    return df


def generate_h3_index(lat, lon, resolution=8):
    return h3.latlng_to_cell(lat, lon, resolution)


def create_pipeline():
    logger.info("Starting data processing pipeline...")

    # 1. Load and Filter Data
    df = process_syke_data()
    if df.empty:
        logger.error("No SYKE data found.")
        return

    # Filter for Week 30 (July 21 - July 27, 2025)
    start_date = pd.Timestamp("2025-07-21T00:00:00Z")
    end_date = pd.Timestamp("2025-07-28T00:00:00Z")

    mask = (df["timestamp"] >= start_date) & (df["timestamp"] < end_date)
    week_df = df.loc[mask].sort_values("timestamp")

    logger.info(f"Filtered {len(week_df)} observations for Week 30.")

    if week_df.empty:
        logger.warning("No observations in Week 30. Using all data for demonstration?")
        # Fallback to all data if empty (though we fetched July 2025, so it should be fine)
        week_df = df.sort_values("timestamp")
        start_date = week_df["timestamp"].min().floor("D")
        end_date = week_df["timestamp"].max().ceil("D")

    # 2. Create Ticks (6-hour intervals)
    # Create a range of bins
    bins = pd.date_range(start=start_date, end=end_date, freq="6h")

    ticks = []

    # Group data by 6h bins
    week_df["time_bin"] = week_df["timestamp"].dt.floor("6h")
    grouped = week_df.groupby("time_bin")

    for i, bin_start in enumerate(bins):
        # Ensure bin_start is timezone aware if needed (pandas usually handles this if start_date is aware)

        # Get events for this bin
        # Note: bin_start in grouped.groups keys might differ if timezone info is lost/gained,
        # but usually safe if consistent.

        bin_events = []
        if bin_start in grouped.groups:
            group = grouped.get_group(bin_start)

            for _, row in group.iterrows():

                # Generate H3
                h3_idx = generate_h3_index(row["lat"], row["lon"], resolution=7)

                # Create Event
                evt_id = f"evt_{row['id']}"

                # Narrative
                narrative = row["description"]
                if len(narrative) > 100:
                    narrative = narrative[:97] + "..."

                event = {
                    "id": evt_id,
                    "region_hint": f"h3:{h3_idx}",
                    "lat": row["lat"],
                    "lon": row["lon"],
                    "radius_km": 2.0,
                    "bloom_index": row["bloom_index"],
                    "intensity_delta": 0.0,
                    "risk_delta": 0.0,
                    "narrative": narrative,
                    "source_observation": {
                        "timestamp": row["timestamp"].isoformat(),
                        "bloom_index_raw": row["bloom_index"],
                        "description": row["description"],
                    },
                }
                bin_events.append(event)

        # Create tick even if empty (or skip? Format implies ticks exist)
        # Let's include empty ticks to maintain timeline structure
        tick = {
            "id": f"t{i}",
            "label": f"T+{i*6:02}h",
            "timestamp": bin_start.isoformat(),
            "events": bin_events,
        }
        ticks.append(tick)

    # Fill in empty ticks if we want continuous time?
    # The example implies continuous ticks.
    # But for sparsity, maybe only ticks with events?
    # Let's stick to ticks with events for now to save space, or fill all.
    # "ticks" array usually implies a timeline.

    # 3. Construct Final JSON

    # Base Snapshot
    base_snapshot = {
        "voxel_date": start_date.strftime("%Y-%m-%d"),
        "voxel_manifest_uri": "gs://algae-voxel-products/voxels/placeholder",
        "notes": "Aggregated citizen observations for Week 30, July 2025.",
    }

    # Try to fetch Järviwiki info for notes
    jw_data = load_json("jarviwiki_page_sinilevatilanne.json")
    if jw_data:
        # Extract snippet
        try:
            pages = jw_data.get("query", {}).get("pages", {})
            for _, p in pages.items():
                rev = p.get("revisions", [{}])[0]
                content = rev.get("*", "")
                if content:
                    base_snapshot["notes"] += f" Järviwiki Context: {content[:200]}..."
        except:
            pass

    output_data = {
        "version": 1,
        "derived_from": "SYKE CitObs July 2025",
        "base_snapshot": base_snapshot,
        "ticks": ticks,
    }

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(output_data, f, indent=2, ensure_ascii=False)

    logger.info(f"Successfully wrote {len(ticks)} ticks to {OUTPUT_FILE}")


if __name__ == "__main__":
    create_pipeline()
