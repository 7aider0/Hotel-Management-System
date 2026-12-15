
from pathlib import Path

# Project root directory
PROJECT_DIR = Path(__file__).resolve().parent.parent

# Main directories
UI_DIR = PROJECT_DIR / "UI"
DATABASE_DIR = PROJECT_DIR / "database"
FACES_DIR = PROJECT_DIR / "Faces"
RECOGNITION_DIR = PROJECT_DIR / "Recognition"
APPLICATION_DIR = PROJECT_DIR / "Application"

# UI directories
IMAGES_DIR = UI_DIR / "Images"
COMPONENTS_DIR = UI_DIR / "components"
PAGES_DIR = UI_DIR / "pages"
MAIN_WINDOW_DIR = UI_DIR / "main_window"

# Other directories
DOCS_DIR = PROJECT_DIR / "Docs"
