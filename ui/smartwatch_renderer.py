import json
import logging
from pathlib import Path
from PyQt6.QtWidgets import QWidget, QVBoxLayout, QLabel
from PyQt6.QtGui import QPixmap
from PyQt6.QtCore import Qt
from config.paths import SKINS_DIR

logger = logging.getLogger(__name__)

class SmartwatchRenderer(QWidget):
    """Renderizador de skins tipo smartwatch con imágenes de fondo."""
    
    def __init__(self, parent: QWidget | None = None):
        super().__init__(parent)
        self.current_skin = "nautica_sport"
        self.skin_config = {}
        self.custom_skins = {}  # Diccionario para skins personalizados
        self._setup_ui()
        self.load_skin(self.current_skin)

    def _setup_ui(self):
        layout = QVBoxLayout()
        layout.setContentsMargins(0, 0, 0, 0)
        
        # Contenedor principal del reloj
        self.clock_container = QWidget()
        self.clock_container.setStyleSheet("background-color: transparent;")
        container_layout = QVBoxLayout(self.clock_container)
        
        # Etiqueta de hora superpuesta
        self.time_overlay = QLabel("00:00")
        self.time_overlay.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.time_overlay.setStyleSheet("""
            font-size: 64px;
            font-weight: bold;
            color: #00FF00;
            background-color: transparent;
        """)
        
        container_layout.addWidget(self.time_overlay)
        layout.addWidget(self.clock_container)
        
        self.setLayout(layout)

    def load_skin(self, skin_name: str):
        """Carga un skin específico desde assets/skins/ o desde custom/."""
        
        # Primero verificar si es un skin personalizado
        if skin_name in self.custom_skins:
            self._load_custom_skin(skin_name)
            return
        
        # Si no, cargar skin estándar
        skin_path = SKINS_DIR / skin_name
        config_file = skin_path / "config.json"
        
        if not config_file.exists():
            logger.error(f"Configuración de skin no encontrada: {config_file}")
            return
        
        try:
            with open(config_file, 'r', encoding='utf-8') as f:
                self.skin_config = json.load(f)
            
            # Cargar imagen de fondo
            bg_path = skin_path / self.skin_config.get("background_image", "background.png")
            if bg_path.exists():
                pixmap = QPixmap(str(bg_path))
                logger.info(f"Skin '{skin_name}' cargado exitosamente.")
            else:
                logger.warning(f"Imagen de fondo no encontrada: {bg_path}")
            
            # Aplicar colores del skin
            time_color = self.skin_config.get("time_color", "#00FF00")
            self.time_overlay.setStyleSheet(f"""
                font-size: 64px;
                font-weight: bold;
                color: {time_color};
                background-color: transparent;
            """)
            
            self.current_skin = skin_name
        except Exception as e:
            logger.error(f"Error cargando skin {skin_name}: {e}")

    def _load_custom_skin(self, skin_name: str):
        """Carga un skin personalizado desde la carpeta custom/."""
        image_path = self.custom_skins.get(skin_name)
        
        if not image_path or not image_path.exists():
            logger.error(f"Imagen de skin personalizado no encontrada: {image_path}")
            return
        
        try:
            pixmap = QPixmap(str(image_path))
            logger.info(f"Skin personalizado '{skin_name}' cargado desde {image_path}")
            
            # Aplicar estilo por defecto para skins personalizados
            self.time_overlay.setStyleSheet("""
                font-size: 64px;
                font-weight: bold;
                color: #FFFFFF;
                background-color: transparent;
            """)
            
            self.current_skin = skin_name
        except Exception as e:
            logger.error(f"Error cargando skin personalizado {skin_name}: {e}")

    def update_time(self, time_str: str):
        """Actualiza la hora en el overlay del smartwatch."""
        self.time_overlay.setText(time_str)

    def get_available_skins(self) -> list[str]:
        """Retorna lista de skins disponibles (estándar + personalizados)."""
        skins = []
        
        # Skins estándar (directorios)
        if SKINS_DIR.exists():
            for d in SKINS_DIR.iterdir():
                if d.is_dir() and d.name != "custom":
                    skins.append(d.name)
        
        # Skins personalizados (imágenes en custom/)
        custom_dir = SKINS_DIR / "custom"
        if custom_dir.exists():
            self._scan_custom_skins()
            skins.extend(self.custom_skins.keys())
        
        return skins

    def _scan_custom_skins(self):
        """Escanea la carpeta custom/ en busca de imágenes .png, .jpg, etc."""
        custom_dir = SKINS_DIR / "custom"
        
        # Crear la carpeta custom si no existe
        if not custom_dir.exists():
            custom_dir.mkdir(parents=True, exist_ok=True)
            logger.info(f"Carpeta de skins personalizados creada: {custom_dir}")
            return
        
        # Extensiones de imagen soportadas (incluye .png)
        image_extensions = {'.png', '.jpeg', '.jpg', '.bmp', '.gif'}
        
        for file_path in custom_dir.iterdir():
            if file_path.is_file() and file_path.suffix.lower() in image_extensions:
                # Usar el nombre del archivo sin extensión como nombre del skin
                skin_name = f"custom_{file_path.stem}"
                self.custom_skins[skin_name] = file_path
                logger.info(f"Skin personalizado detectado: {skin_name} -> {file_path}")