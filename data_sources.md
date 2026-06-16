# Data Sources — Geospatial Tourism Analyzer

All datasets are freely available. No registration required unless noted.

---

## 1. Alberta Tourism Region Boundaries
- **Format:** Shapefile (.zip)
- **Source:** Alberta Open Data Portal
- **URL:** https://open.alberta.ca/opendata/tourism-regions
- **File to download:** Look for "Tourism Regions GIS Data" — download the .zip
- **Save to:** `data/shapefiles/tourism_regions/`
- **What it gives you:** Polygon boundaries for each of Alberta's tourism zones.
  This is the geographic frame for every spatial analysis in the project.

---

## 2. Statistics Canada — Travel Survey of Residents (TSR)
- **Format:** CSV
- **Source:** Statistics Canada, Table 24-10-0030-01
- **URL:** https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=2410003001
- **File to download:** Download full table as CSV
- **Save to:** `data/raw/travel_survey.csv`
- **What it gives you:** Visitor volumes, trip purposes, and spending by province/region.
  We filter to Alberta trips to understand visitor flow.

---

## 3. Statistics Canada — 2021 Census Community Profiles (Alberta)
- **Format:** CSV
- **Source:** Statistics Canada, 2021 Census
- **URL:** https://www12.statcan.gc.ca/census-recensement/2021/dp-pd/prof/details/download-telecharger.cfm
- **File to download:** Select "Alberta" and download the subdivision-level CSV
- **Save to:** `data/raw/census_alberta_2021.csv`
- **What it gives you:** Population, age distribution, income, and household data
  for every census subdivision in Alberta. Used for demographic trend analysis.

---

## 4. Parks Canada — Visitor Attendance by Site
- **Format:** CSV (or Excel)
- **Source:** Parks Canada Open Data
- **URL:** https://open.canada.ca/data/en/dataset/a0e0f2a4-5b0c-4b5c-a0b1-5b0c4b5b5b0c
- **Search for:** "Parks Canada visitor attendance statistics"
- **Save to:** `data/raw/parks_canada_attendance.csv`
- **What it gives you:** Annual visitor counts for Banff, Jasper, and other national parks.
  Used to anchor the visitor density model with known ground-truth data.

---

## 5. Statistics Canada — National Road Network (Alberta)
- **Format:** Shapefile (.zip)
- **Source:** Statistics Canada, Road Network Files
- **URL:** https://www12.statcan.gc.ca/census-recensement/2021/geo/sip-pis/rnf-frr/index-eng.cfm
- **File to download:** Alberta — Road Network File, 2021 Census
- **Save to:** `data/shapefiles/road_network/`
- **What it gives you:** Highway and road geometry for Alberta.
  Used to compute road accessibility scores for each tourism zone.

---

## 6. Alberta Recreation Areas (Optional, enrichment)
- **Format:** GeoJSON
- **Source:** Alberta Open Data Portal
- **URL:** https://open.alberta.ca/opendata
- **Search for:** "provincial parks Alberta" or "recreation areas GIS"
- **Save to:** `data/shapefiles/recreation_areas/`
- **What it gives you:** Locations of campgrounds, day-use areas, and trail access points.
  Used to measure recreation infrastructure density per zone.

---

## Notes on data quality

- Statistics Canada data is high quality but often aggregated to province or CMA level.
  For sub-regional analysis, we will interpolate and estimate where needed.
- Alberta Open Data shapefiles may use a provincial coordinate system (NAD83 / Alberta 3TM).
  We will reproject everything to EPSG:4326 (WGS84) as a standard in Layer 3.
- If a download link is stale, search the dataset name on open.canada.ca or open.alberta.ca.
  These portals reorganize periodically.
