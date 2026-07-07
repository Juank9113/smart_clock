import logging
from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                             QListWidget, QListWidgetItem, QPushButton, QTabWidget)
from PyQt6.QtCore import Qt, pyqtSignal
from core.alarm_manager import AlarmManager
from core.event_manager import EventManager
from utils.formatters import format_alarm_time

logger = logging.getLogger(__name__)

class Dashboard(QWidget):
    """Panel de control principal para alarmas y eventos."""
    
    alarm_triggered = pyqtSignal(dict)  # Señal cuando una alarma debe sonar
    
    def __init__(self, alarm_manager: AlarmManager, event_manager: EventManager, parent: QWidget | None = None):
        super().__init__(parent)
        self.alarm_manager = alarm_manager
        self.event_manager = event_manager
        self._setup_ui()
        self.refresh_data()

    def _setup_ui(self):
        layout = QVBoxLayout()
        
        # Tabs para alarmas y eventos
        self.tabs = QTabWidget()
        
        # Tab de Alarmas
        self.alarms_tab = QWidget()
        alarms_layout = QVBoxLayout()
        
        self.alarms_list = QListWidget()
        self.alarms_list.setStyleSheet("""
            QListWidget {
                background-color: #1E1E1E;
                color: #E0E0E0;
                border: 1px solid #333;
                border-radius: 4px;
            }
            QListWidget::item {
                padding: 10px;
                border-bottom: 1px solid #333;
            }
            QListWidget::item:selected {
                background-color: #BB86FC;
                color: black;
            }
        """)
        
        btn_layout = QHBoxLayout()
        self.btn_add_alarm = QPushButton("➕ Nueva Alarma")
        self.btn_delete_alarm = QPushButton("🗑️ Eliminar")
        self.btn_toggle_alarm = QPushButton("⏸️ Activar/Desactivar")
        
        btn_layout.addWidget(self.btn_add_alarm)
        btn_layout.addWidget(self.btn_toggle_alarm)
        btn_layout.addWidget(self.btn_delete_alarm)
        
        alarms_layout.addWidget(QLabel("📋 Mis Alarmas"))
        alarms_layout.addWidget(self.alarms_list)
        alarms_layout.addLayout(btn_layout)
        
        self.alarms_tab.setLayout(alarms_layout)
        self.tabs.addTab(self.alarms_tab, "Alarmas")
        
        # Tab de Eventos
        self.events_tab = QWidget()
        events_layout = QVBoxLayout()
        
        self.events_list = QListWidget()
        self.events_list.setStyleSheet("""
            QListWidget {
                background-color: #1E1E1E;
                color: #E0E0E0;
                border: 1px solid #333;
                border-radius: 4px;
            }
            QListWidget::item {
                padding: 10px;
                border-bottom: 1px solid #333;
            }
        """)
        
        btn_layout_events = QHBoxLayout()
        self.btn_add_event = QPushButton("➕ Nuevo Evento")
        self.btn_delete_event = QPushButton("🗑️ Eliminar")
        
        btn_layout_events.addWidget(self.btn_add_event)
        btn_layout_events.addWidget(self.btn_delete_event)
        
        events_layout.addWidget(QLabel("📅 Próximos Eventos"))
        events_layout.addWidget(self.events_list)
        events_layout.addLayout(btn_layout_events)
        
        self.events_tab.setLayout(events_layout)
        self.tabs.addTab(self.events_tab, "Eventos")
        
        layout.addWidget(self.tabs)
        self.setLayout(layout)
        
        # Conectar señales
        self.btn_add_alarm.clicked.connect(self._on_add_alarm)
        self.btn_delete_alarm.clicked.connect(self._on_delete_alarm)
        self.btn_toggle_alarm.clicked.connect(self._on_toggle_alarm)
        self.btn_add_event.clicked.connect(self._on_add_event)
        self.btn_delete_event.clicked.connect(self._on_delete_event)
        
        logger.info("Dashboard inicializado.")

    def refresh_data(self):
        """Recarga alarmas y eventos desde los managers."""
        self._refresh_alarms()
        self._refresh_events()

    def _refresh_alarms(self):
        self.alarms_list.clear()
        for alarm in self.alarm_manager.get_all_alarms():
            time_formatted = format_alarm_time(alarm["time"])
            status = "✅" if alarm["enabled"] else "⏸️"
            item_text = f"{status} {time_formatted} - {alarm['label']}"
            item = QListWidgetItem(item_text)
            item.setData(Qt.ItemDataRole.UserRole, alarm["id"])
            self.alarms_list.addItem(item)

    def _refresh_events(self):
        self.events_list.clear()
        for event in self.event_manager.get_upcoming_events()[:10]:  # Top 10
            item_text = f"📌 {event['date']} {event['time']} - {event['title']}"
            item = QListWidgetItem(item_text)
            item.setData(Qt.ItemDataRole.UserRole, event["id"])
            self.events_list.addItem(item)

    def _on_add_alarm(self):
        from ui.alarm_dialog import AlarmDialog
        dialog = AlarmDialog(parent=self.window())
        if dialog.exec():
            alarm_data = dialog.get_alarm_data()
            self.alarm_manager.add_alarm(**alarm_data)
            self.refresh_data()

    def _on_delete_alarm(self):
        current_item = self.alarms_list.currentItem()
        if current_item:
            alarm_id = current_item.data(Qt.ItemDataRole.UserRole)
            self.alarm_manager.delete_alarm(alarm_id)
            self.refresh_data()

    def _on_toggle_alarm(self):
        current_item = self.alarms_list.currentItem()
        if current_item:
            alarm_id = current_item.data(Qt.ItemDataRole.UserRole)
            self.alarm_manager.toggle_alarm(alarm_id)
            self.refresh_data()

    def _on_add_event(self):
        from ui.event_dialog import EventDialog
        dialog = EventDialog(parent=self.window())
        if dialog.exec():
            event_data = dialog.get_event_data()
            self.event_manager.add_event(**event_data)
            self.refresh_data()

    def _on_delete_event(self):
        current_item = self.events_list.currentItem()
        if current_item:
            event_id = current_item.data(Qt.ItemDataRole.UserRole)
            self.event_manager.delete_event(event_id)
            self.refresh_data()