"""
Download all geospatial boundary files needed for the project.
Run from inside your tourism_analyzer/ folder with venv active.

    python scripts/download_geodata.py
"""

import os
import zipfile
import urllib.request

SHAPEFILES_DIR = "data/shapefiles"

# Statistics Canada 2021 Census Boundary Files — Open Government Licence Canada
# Naming convention:
#   l   = cartographic (land mass only — better for display maps)
#   csd = census subdivisions  (municipalities and rural areas)
#   er  = economic regions     (broader planning/tourism zones)
#   cd  = census divisions     (counties / regional districts)
#   000 = all of Canada (we filter to Alberta in Python using PRUID == '48')
#   b   = basic attribute set
#   21  = 2021 census
#   a   = ArcGIS shapefile format
#   _e  = English

DOWNLOADS = [
    {
        "name": "Census subdivisions (all municipalities — we filter to Alberta)",
        "url": (
            "https://www12.statcan.gc.ca/census-recensement/2021/geo/sip-pis/"
            "boundary-limites/files-fichiers/lcsd000b21a_e.zip"
        ),
        "folder": os.path.join(SHAPEFILES_DIR, "census_subdivisions"),
        "zip_name": "lcsd000b21a_e.zip",
    },
    {
        "name": "Economic regions (broad planning zones, includes Alberta corridors)",
        "url": (
            "https://www12.statcan.gc.ca/census-recensement/2021/geo/sip-pis/"
            "boundary-limites/files-fichiers/ler_000b21a_e.zip"
        ),
        "folder": os.path.join(SHAPEFILES_DIR, "economic_regions"),
        "zip_name": "ler_000b21a_e.zip",
    },
    {
        "name": "Census divisions (counties and regional districts)",
        "url": (
            "https://www12.statcan.gc.ca/census-recensement/2021/geo/sip-pis/"
            "boundary-limites/files-fichiers/lcd_000b21a_e.zip"
        ),
        "folder": os.path.join(SHAPEFILES_DIR, "census_divisions"),
        "zip_name": "lcd_000b21a_e.zip",
    },
]


def download_and_unzip(entry):
    folder   = entry["folder"]
    zip_path = os.path.join(folder, entry["zip_name"])

    os.makedirs(folder, exist_ok=True)

    # Skip if .shp already present
    existing = [f for f in os.listdir(folder) if f.endswith(".shp")]
    if existing:
        print(f"  SKIP  already exists: {existing[0]}")
        return

    print(f"  Downloading: {entry['name']}")

    try:
        req = urllib.request.Request(
            entry["url"],
            headers={"User-Agent": "Mozilla/5.0 (research / open-data project)"}
        )
        with urllib.request.urlopen(req, timeout=90) as resp:
            total      = int(resp.headers.get("Content-Length", 0))
            downloaded = 0
            with open(zip_path, "wb") as f:
                while True:
                    chunk = resp.read(65536)
                    if not chunk:
                        break
                    f.write(chunk)
                    downloaded += len(chunk)
                    if total:
                        print(f"\r  {downloaded/total*100:.0f}%", end="", flush=True)
        print()

        with zipfile.ZipFile(zip_path, "r") as z:
            z.extractall(folder)
        os.remove(zip_path)

        shp = [f for f in os.listdir(folder) if f.endswith(".shp")]
        print(f"  Saved:  {shp[0] if shp else 'WARNING: no .shp found'}")

    except Exception as err:
        print(f"\n  FAILED automatically. Download manually instead:")
        print(f"  1. Open this URL in your browser:")
        print(f"     {entry['url']}")
        print(f"  2. Save the .zip file")
        print(f"  3. Unzip it into:  {folder}/")
        print(f"  Error was: {err}")


def main():
    print("=" * 58)
    print("Geospatial boundary file downloader")
    print("Source: Statistics Canada 2021 Census (Open Govt Licence)")
    print("=" * 58)
    for entry in DOWNLOADS:
        print()
        download_and_unzip(entry)
    print()
    print("Done. Files are in data/shapefiles/")
    print("Open notebooks/01_data_loading.ipynb to continue.")


if __name__ == "__main__":
    main()