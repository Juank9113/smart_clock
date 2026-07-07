from pathlib import Path

# Ruta raíz del proyecto (donde está main.py)
BASE_DIR = Path(__file__).resolve().parent.parent

# Directorios principales
ASSETS_DIR = BASE_DIR / "assets"
DATA_DIR = BASE_DIR / "data"
CONFIG_DIR = BASE_DIR / "config"

# Subdirectorios de Assets
SKINS_DIR = ASSETS_DIR / "skins"
FONTS_DIR = ASSETS_DIR / "fonts"
SOUNDS_DIR = ASSETS_DIR / "sounds"
ICONS_DIR = ASSETS_DIR / "icons"
STYLES_DIR = BASE_DIR / "ui" / "styles"

# Archivos de datos y configuración
ALARMS_FILE = DATA_DIR / "alarms.json"
EVENTS_FILE = DATA_DIR / "events.json"
SETTINGS_FILE = DATA_DIR / "settings.json"
CREDENTIALS_FILE = BASE_DIR / "credentials.json"
TOKEN_FILE = BASE_DIR / "token.pickle"