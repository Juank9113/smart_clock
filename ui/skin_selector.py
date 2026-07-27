import logging
from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                             QListWidget, QListWidgetItem, QPushButton, QFileDialog)
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QDesktopServices
from PyQt6.QtCore import QUrl
from ui.smartwatch_renderer import SmartwatchRenderer
from config.paths import SKINS_DIR

logger = logging.getLogger(__name__)

class SkinSelector(QWidget):
    """Selector visual de skins para el reloj."""
    
    skin_changed = pyqtSignal(str)  # Señal emitida cuando se cambia el skin
    
    def __init__(self, renderer: SmartwatchRenderer, parent: QWidget | None = None):
        super().__init__(parent)
        self.renderer = renderer
        self._setup_ui()

    def _setup_ui(self):
        layout = QVBoxLayout()
        
        layout.addWidget(QLabel("🎨 Selecciona un Skin"))
        
        self.skins_list = QListWidget()
        self.skins_list.setStyleSheet("""
            QListWidget {
                background-color: #1E1E1E;
                color: #E0E0E0;
                border: 1px solid #333;
                border-radius: 4px;
            }
            QListWidget::item {
                padding: 15px;
                font-size: 16px;
            }
            QListWidget::item:selected {
                background-color: #BB86FC;
                color: black;
            }
        """)
        
        # Cargar skins disponibles
        for skin in self.renderer.get_available_skins():
            item = QListWidgetItem(f"⌚ {skin.replace('_', ' ').title()}")
            item.setData(Qt.ItemDataRole.UserRole, skin)
            self.skins_list.addItem(item)
        
        btn_layout = QHBoxLayout()
        self.btn_apply = QPushButton("✅ Aplicar")
        self.btn_preview = QPushButton("👁️ Vista Previa")
        self.btn_open_folder = QPushButton("📂 Abrir Carpeta Skins")
        self.btn_add_skin = QPushButton("➕ Agregar Skin")
        
        btn_layout.addWidget(self.btn_open_folder)
        btn_layout.addWidget(self.btn_add_skin)
        btn_layout.addStretch()
        btn_layout.addWidget(self.btn_preview)
        btn_layout.addWidget(self.btn_apply)
        
        layout.addWidget(self.skins_list)
        layout.addLayout(btn_layout)
        
        self.setLayout(layout)
        
        # Conectar señales
        self.btn_apply.clicked.connect(self._on_apply_skin)
        self.btn_preview.clicked.connect(self._on_preview_skin)
        self.skins_list.itemDoubleClicked.connect(self._on_apply_skin)
        self.btn_open_folder.clicked.connect(self._open_skins_folder)
        self.btn_add_skin.clicked.connect(self._add_new_skin)
        
        logger.info("SkinSelector inicializado.")

    def _on_apply_skin(self):
        current_item = self.skins_list.currentItem()
        if current_item:
            skin_name = current_item.data(Qt.ItemDataRole.UserRole)
            self.renderer.load_skin(skin_name)
            self.skin_changed.emit(skin_name)
            logger.info(f"Skin aplicado: {skin_name}")

    def _on_preview_skin(self):
        current_item = self.skins_list.currentItem()
        if current_item:
            skin_name = current_item.data(Qt.ItemDataRole.UserRole)
            # Aquí podrías mostrar una vista previa en un diálogo
            logger.info(f"Vista previa de skin: {skin_name}")

    def _open_skins_folder(self):
        """Abre la carpeta de skins personalizados en el explorador de archivos."""
        custom_dir = SKINS_DIR / "custom"
        
        # Crear la carpeta si no existe
        if not custom_dir.exists():
            custom_dir.mkdir(parents=True, exist_ok=True)
        
        # Abrir la carpeta en el explorador de archivos del sistema
        QDesktopServices.openUrl(QUrl.fromLocalFile(str(custom_dir)))
        logger.info(f"Carpeta de skins abierta: {custom_dir}")

    def _add_new_skin(self):
        """Permite al usuario seleccionar un archivo .png y agregarlo como skin."""
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Seleccionar Skin",
            "",
            "Imágenes (*.png *.jpg *.jpeg *.bmp *.gif)"
        )
        
        if file_path:
            from pathlib import Path
            import shutil
            
            source_path = Path(file_path)
            custom_dir = SKINS_DIR / "custom"
            
            # Crear la carpeta si no existe
            if not custom_dir.exists():
                custom_dir.mkdir(parents=True, exist_ok=True)
            
            # Copiar el archivo a la carpeta custom
            dest_path = custom_dir / source_path.name
            
            # Si ya existe, agregar un número para evitar sobrescribir
            counter = 1
            while dest_path.exists():
                stem = source_path.stem
                suffix = source_path.suffix
                dest_path = custom_dir / f"{stem}_{counter}{suffix}"
                counter += 1
            
            try:
                shutil.copy2(source_path, dest_path)
                logger.info(f"Skin copiado a: {dest_path}")
                
                # Recargar la lista de skins
                self._refresh_skins_list()
                
                # Seleccionar el nuevo skin
                skin_name = f"custom_{dest_path.stem}"
                for i in range(self.skins_list.count()):
                    item = self.skins_list.item(i)
                    if item.data(Qt.ItemDataRole.UserRole) == skin_name:
                        self.skins_list.setCurrentItem(item)
                        break
                
            except Exception as e:
                logger.error(f"Error al copiar el skin: {e}")

    def _refresh_skins_list(self):
        """Refresca la lista de skins disponibles."""
        current_selection = None
        current_item = self.skins_list.currentItem()
        if current_item:
            current_selection = current_item.data(Qt.ItemDataRole.UserRole)
        
        # Limpiar lista actual
        self.skins_list.clear()
        
        # Recargar renderer para detectar nuevos skins
        self.renderer._scan_custom_skins()
        
        # Volver a llenar la lista
        for skin in self.renderer.get_available_skins():
            item = QListWidgetItem(f"⌚ {skin.replace('_', ' ').title()}")
            item.setData(Qt.ItemDataRole.UserRole, skin)
            self.skins_list.addItem(item)
        
        # Restaurar selección si es posible
        if current_selection:
            for i in range(self.skins_list.count()):
                item = self.skins_list.item(i)
                if item.data(Qt.ItemDataRole.UserRole) == current_selection:
                    self.skins_list.setCurrentItem(item)
                    break