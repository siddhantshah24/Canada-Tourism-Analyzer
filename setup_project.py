"""
Run this once from inside your tourism_analyzer/ folder.
It creates every directory the project needs.
"""
import os

FOLDERS = [
    "data/raw",
    "data/processed",
    "data/shapefiles",
    "notebooks",
    "scripts",
    "outputs/maps",
    "outputs/reports",
]

def setup():
    print("Creating project structure...\n")
    for folder in FOLDERS:
        os.makedirs(folder, exist_ok=True)
        print(f"  {folder}/")
    
        # .gitkeep files so empty folders are tracked by git
        keep = os.path.join(folder, ".gitkeep")
        with open(keep, "w") as f:
            f.write("")

    print("\nDone. Your project is ready.")
    print("Next step: jupyter notebook")

if __name__ == "__main__":
    setup()
