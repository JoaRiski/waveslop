Sample data

```json
{
  "version": 1,
  "derived_from": "CYANO_EXAMPLE_DATA/cyano_events.json",
  "base_snapshot": {
    "voxel_date": "2025-11-09",
    "voxel_manifest_uri": "gs://algae-voxel-products/voxels/2025-11-09/manifest.json",
    "notes": "Manual sample derived from citizen cyanobacteria reports"
  },
  "ticks": [
    {
      "id": "t0",
      "label": "T+00h",
      "timestamp": "2025-11-10T10:35:59.213333Z",
      "events": [
        {
          "id": "evt_vaasa_20251110",
          "region_hint": "h3:demo4",
          "lat": 63.32673,
          "lon": 21.1468,
          "radius_km": 8.0,
          "bloom_index": 2,
          "intensity_delta": 0.24,
          "risk_delta": 0.12,
          "narrative": "Levää suurella alueella ilmestyi kun tuuli kääntyi pohjoiseen.",
          "source_observation": {
            "timestamp": "2025-11-10T10:35:59.213333",
            "bloom_index_raw": 2,
            "description": "Levää suurella alueella ilmestyi kun tuuli kääntyi pohjoiseen "
          }
        },
        {
          "id": "evt_ristiina_20251110",
          "region_hint": "h3:demo3",
          "lat": 61.50385,
          "lon": 27.26195,
          "radius_km": 4.0,
          "bloom_index": 2,
          "intensity_delta": 0.18,
          "risk_delta": 0.08,
          "narrative": "Sinilevää rannassa ohuita vihreitä raitoja tyynessä vedessä.",
          "source_observation": {
            "timestamp": "2025-11-10T12:37:14.326666",
            "bloom_index_raw": 2,
            "description": "Sinilevää rannassa  ohuita vihreitä raitoja tyynessä vedessä."
          }
        }
      ]
    },
    {
      "id": "t1",
      "label": "T+06h",
      "timestamp": "2025-11-11T11:07:59.703333Z",
      "events": [
        {
          "id": "evt_pokkaanlahti_20251111",
          "region_hint": "h3:demo3",
          "lat": 61.50434,
          "lon": 27.2554,
          "radius_km": 5.0,
          "bloom_index": 2,
          "intensity_delta": 0.16,
          "risk_delta": 0.07,
          "narrative": "Leväjuovat pakkautuivat tyynellä säällä Pökkäänlahden perukkaan.",
          "source_observation": {
            "timestamp": "2025-11-11T11:07:59.703333",
            "bloom_index_raw": 2,
            "description": "Leväjuovat levittäytyneet tyynellä säällä Pökkäänlahden pohjukkaan. 11.11.2025. "
          }
        },
        {
          "id": "evt_helfi_20251111",
          "region_hint": "h3:demo2",
          "lat": 60.3386,
          "lon": 24.3607,
          "radius_km": 6.0,
          "bloom_index": 1,
          "intensity_delta": 0.08,
          "risk_delta": 0.03,
          "narrative": "Helsingin rannassa ohut pintamatto, harvinaista marraskuussa.",
          "source_observation": {
            "timestamp": "2025-11-11T13:50:03.913333",
            "bloom_index_raw": 1,
            "description": "Sinilevää havaittu Lauttasaaren edustalla."
          }
        }
      ]
    },
    {
      "id": "t2",
      "label": "T+12h",
      "timestamp": "2025-11-13T19:50:03.856666Z",
      "events": [
        {
          "id": "evt_lake_mansala_20251113",
          "region_hint": "h3:demo",
          "lat": 61.28188,
          "lon": 24.71633,
          "radius_km": 3.0,
          "bloom_index": 1,
          "intensity_delta": 0.05,
          "risk_delta": 0.02,
          "narrative": "Järven poukamassa havaittiin kapea sinilevä juova.",
          "source_observation": {
            "timestamp": "2025-11-13T19:50:03.856666",
            "bloom_index_raw": 1,
            "description": "Sinilevä juova tyynessä rantavedessä."
          }
        },
        {
          "id": "evt_hanko_20251108",
          "region_hint": "h3:demo2",
          "lat": 60.28928,
          "lon": 23.85456,
          "radius_km": 10.0,
          "bloom_index": 3,
          "intensity_delta": 0.32,
          "risk_delta": 0.18,
          "narrative": "Hangon uloimmilla saarilla sinilevää lauttoina ja tasaisena massana.",
          "source_observation": {
            "timestamp": "2025-11-08T13:35:35.640000",
            "bloom_index_raw": 3,
            "description": "Sinilevää pieninä lauttoina ja tasaisena massana"
          }
        }
      ]
    },
    {
      "id": "t3",
      "label": "T+18h",
      "timestamp": "2025-11-14T16:50:07.593333Z",
      "events": [
        {
          "id": "evt_radar_gulf_20251114",
          "region_hint": "h3:demo2",
          "lat": 60.99925,
          "lon": 24.50923,
          "radius_km": 6.0,
          "bloom_index": 1,
          "intensity_delta": 0.06,
          "risk_delta": 0.02,
          "narrative": "Gulf of Finland shoreline sai uuden havainnon 14.11.",
          "source_observation": {
            "timestamp": "2025-11-14T16:50:07.593333",
            "bloom_index_raw": 1,
            "description": "Rannan suojaisessa osassa ohut sinileväkalvo."
          }
        },
        {
          "id": "evt_kuopio_valkeinen_20251114",
          "region_hint": "h3:demo3",
          "lat": 62.88739,
          "lon": 27.66241,
          "radius_km": 2.0,
          "bloom_index": 3,
          "intensity_delta": 0.34,
          "risk_delta": 0.2,
          "narrative": "Valkeisenlammessa sinilevää ajautui patsaan ympärille vielä sateen jälkeen.",
          "source_observation": {
            "timestamp": "2025-11-14T13:50:09.870000",
            "bloom_index_raw": 2,
            "description": "Valkeisenlammessa vihreää sinilevää ja rannan hiekalla patsaan edessä."
          }
        }
      ]
    }
  ]
}
```
