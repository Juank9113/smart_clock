import logging
from PyQt6.QtWidgets import (QDialog, QVBoxLayout, QHBoxLayout, QLabel, 
                             QTimeEdit, QLineEdit, QCheckBox, QPushButton, QGroupBox)
from PyQt6.QtCore import Qt, QTime

logger = logging.getLogger(__name__)

class AlarmDialog(QDialog):
    """Diálogo para crear o editar alarmas."""
    
    def __init__(self, parent: QWidget | None = None):
        super().__init__(parent)
        self.setWindowTitle("Nueva Alarma")
        self.setModal(True)
        self.resize(400, 300)
        self._setup_ui()

    def _setup_ui(self):
        layout = QVBoxLayout()
        
        # Grupo de hora
        time_group = QGroupBox("Hora de la Alarma")
        time_layout = QVBoxLayout()
        
        self.time_edit = QTimeEdit()
        self.time_edit.setDisplayFormat("HH:mm")
        self.time_edit.setTime(QTime.currentTime())
        self.time_edit.setStyleSheet("""
            QTimeEdit {
                font-size: 24px;
                padding: 10px;
                background-color: #2E2E2E;
                color: #00FF00;
                border: 2px solid #BB86FC;
                border-radius: 4px;
            }
        """)
        
        time_layout.addWidget(self.time_edit)
        time_group.setLayout(time_layout)
        
        # Grupo de etiqueta
        label_group = QGroupBox("Etiqueta")
        label_layout = QVBoxLayout()
        
        self.label_edit = QLineEdit()
        self.label_edit.setPlaceholderText("Ej: Despertar, Reunión, etc.")
        self.label_edit.setStyleSheet("""
            QLineEdit {
                padding: 8px;
                background-color: #2E2E2E;
                color: #E0E0E0;
                border: 1px solid #555;
                border-radius: 4px;
            }
        """)
        
        label_layout.addWidget(self.label_edit)
        label_group.setLayout(label_layout)
        
        # Grupo de días
        days_group = QGroupBox("Repetir")
        days_layout = QHBoxLayout()
        
        self.day_checks = []
        days = ["Lun", "Mar", "Mié", "Jue", "Vie", "Sáb", "Dom"]
        for i, day in enumerate(days):
            cb = QCheckBox(day)
            cb.setChecked(True)  # Todos los días por defecto
            self.day_checks.append(cb)
            days_layout.addWidget(cb)
        
        days_group.setLayout(days_layout)
        
        # Botones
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
            QPushButton:hover {
                background-color: #9D6FE8;
            }
        """)
        
        btn_layout.addWidget(self.btn_save)
        btn_layout.addWidget(self.btn_cancel)
        
        # Agregar todo al layout principal
        layout.addWidget(time_group)
        layout.addWidget(label_group)
        layout.addWidget(days_group)
        layout.addLayout(btn_layout)
        
        self.setLayout(layout)
        
        # Conectar señales
        self.btn_save.clicked.connect(self.accept)
        self.btn_cancel.clicked.connect(self.reject)

    def get_alarm_data(self) -> dict:
        """Retorna los datos de la alarma en formato dict."""
        time_str = self.time_edit.time().toString("HH:mm")
        label = self.label_edit.text() or "Alarma"
        days = [i for i, cb in enumerate(self.day_checks) if cb.isChecked()]
        
        return {
            "time": time_str,
            "label": label,
            "days": days,
            "enabled": True
        }