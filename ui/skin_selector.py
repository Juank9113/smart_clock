import logging
from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                             QListWidget, QListWidgetItem, QPushButton)
from PyQt6.QtCore import Qt, pyqtSignal
from ui.smartwatch_renderer import SmartwatchRenderer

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
        
        btn_layout.addWidget(self.btn_preview)
        btn_layout.addWidget(self.btn_apply)
        
        layout.addWidget(self.skins_list)
        layout.addLayout(btn_layout)
        
        self.setLayout(layout)
        
        # Conectar señales
        self.btn_apply.clicked.connect(self._on_apply_skin)
        self.btn_preview.clicked.connect(self._on_preview_skin)
        self.skins_list.itemDoubleClicked.connect(self._on_apply_skin)
        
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