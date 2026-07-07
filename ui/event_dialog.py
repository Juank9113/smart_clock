import logging
from PyQt6.QtWidgets import (QDialog, QVBoxLayout, QLabel, QDateEdit, 
                             QTimeEdit, QLineEdit, QTextEdit, QPushButton)
from PyQt6.QtCore import Qt, QDate, QTime

logger = logging.getLogger(__name__)

class EventDialog(QDialog):
    """Diálogo para crear o editar eventos."""
    
    def __init__(self, parent: QWidget | None = None):
        super().__init__(parent)
        self.setWindowTitle("Nuevo Evento")
        self.setModal(True)
        self.resize(450, 400)
        self._setup_ui()

    def _setup_ui(self):
        layout = QVBoxLayout()
        
        # Título
        layout.addWidget(QLabel("📅 Título del Evento"))
        self.title_edit = QLineEdit()
        self.title_edit.setPlaceholderText("Ej: Cumpleaños de Juan, Reunión de trabajo")
        self.title_edit.setStyleSheet("""
            QLineEdit {
                padding: 8px;
                background-color: #2E2E2E;
                color: #E0E0E0;
                border: 1px solid #555;
                border-radius: 4px;
            }
        """)
        layout.addWidget(self.title_edit)
        
        # Fecha
        layout.addWidget(QLabel("📆 Fecha"))
        self.date_edit = QDateEdit()
        self.date_edit.setCalendarPopup(True)
        self.date_edit.setDate(QDate.currentDate())
        self.date_edit.setDisplayFormat("yyyy-MM-dd")
        self.date_edit.setStyleSheet("""
            QDateEdit {
                padding: 8px;
                background-color: #2E2E2E;
                color: #E0E0E0;
                border: 1px solid #555;
                border-radius: 4px;
            }
        """)
        layout.addWidget(self.date_edit)
        
        # Hora
        layout.addWidget(QLabel("⏰ Hora"))
        self.time_edit = QTimeEdit()
        self.time_edit.setTime(QTime.currentTime())
        self.time_edit.setDisplayFormat("HH:mm")
        self.time_edit.setStyleSheet("""
            QTimeEdit {
                padding: 8px;
                background-color: #2E2E2E;
                color: #E0E0E0;
                border: 1px solid #555;
                border-radius: 4px;
            }
        """)
        layout.addWidget(self.time_edit)
        
        # Descripción
        layout.addWidget(QLabel("📝 Descripción (opcional)"))
        self.desc_edit = QTextEdit()
        self.desc_edit.setPlaceholderText("Detalles del evento...")
        self.desc_edit.setMaximumHeight(100)
        self.desc_edit.setStyleSheet("""
            QTextEdit {
                padding: 8px;
                background-color: #2E2E2E;
                color: #E0E0E0;
                border: 1px solid #555;
                border-radius: 4px;
            }
        """)
        layout.addWidget(self.desc_edit)
        
        # Botones
        from PyQt6.QtWidgets import QHBoxLayout
        btn_layout = QHBoxLayout()
        self.btn_save = QPushButton("💾 Guardar")
        self.btn_cancel = QPushButton("❌ Cancelar")
        
        self.btn_save.setStyleSheet("""
            QPushButton {
                background-color: #BB86FC;
                color: black;
                padding: 10px 20px;
                border-radius: 4px;
                font-weight: bold;
            }
        """)
        
        btn_layout.addWidget(self.btn_save)
        btn_layout.addWidget(self.btn_cancel)
        layout.addLayout(btn_layout)
        
        self.setLayout(layout)
        
        # Conectar señales
        self.btn_save.clicked.connect(self.accept)
        self.btn_cancel.clicked.connect(self.reject)

    def get_event_data(self) -> dict:
        """Retorna los datos del evento en formato dict."""
        title = self.title_edit.text() or "Evento sin título"
        date = self.date_edit.date().toString("yyyy-MM-dd")
        time = self.time_edit.time().toString("HH:mm")
        description = self.desc_edit.toPlainText()
        
        return {
            "title": title,
            "date": date,
            "time": time,
            "description": description
        }