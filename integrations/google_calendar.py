import os
import logging
from datetime import datetime, timedelta
from typing import List, Dict
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from config.settings import SCOPES
from config.paths import TOKEN_FILE, CREDENTIALS_FILE

logger = logging.getLogger(__name__)

class GoogleCalendarIntegration:
    """Integración completa con Google Calendar API."""
    
    def __init__(self):
        self.service = None
        self._authenticate()

    def _authenticate(self):
        """Autentica con Google y obtiene el servicio de Calendar."""
        creds = None
        
        # Cargar token existente
        if TOKEN_FILE.exists():
            try:
                creds = Credentials.from_authorized_user_file(str(TOKEN_FILE), SCOPES)
            except Exception as e:
                logger.error(f"Error cargando token: {e}")
                creds = None
        
        # Si no hay creds o son inválidas, autenticar de nuevo
        if not creds or not creds.valid:
            if creds and creds.expired and creds.refresh_token:
                try:
                    creds.refresh(Request())
                    logger.info("Token renovado exitosamente.")
                except Exception as e:
                    logger.error(f"Error renovando token: {e}")
                    creds = None
            
            if not creds:
                if not CREDENTIALS_FILE.exists():
                    logger.error(f"No se encontró {CREDENTIALS_FILE}. Descarga las credenciales de Google Cloud Console.")
                    return
                
                try:
                    flow = InstalledAppFlow.from_client_secrets_file(str(CREDENTIALS_FILE), SCOPES)
                    creds = flow.run_local_server(port=8080)
                    
                    # Guardar token para futuras ejecuciones
                    with open(TOKEN_FILE, 'w') as token:
                        token.write(creds.to_json())
                    logger.info("Autenticación exitosa. Token guardado.")
                except Exception as e:
                    logger.error(f"Error en flujo de autenticación: {e}")
                    return
        
        # Construir servicio
        try:
            self.service = build('calendar', 'v3', credentials=creds)
            logger.info("Servicio de Google Calendar inicializado.")
        except Exception as e:
            logger.error(f"Error construyendo servicio de Calendar: {e}")

    def get_upcoming_events(self, max_results: int = 10) -> List[Dict]:
        """Obtiene los próximos eventos del calendario principal."""
        if not self.service:
            logger.warning("Servicio no disponible. Retornando lista vacía.")
            return []
        
        try:
            now = datetime.utcnow().isoformat() + 'Z'
            events_result = self.service.events().list(
                calendarId='primary',
                timeMin=now,
                maxResults=max_results,
                singleEvents=True,
                orderBy='startTime'
            ).execute()
            
            events = events_result.get('items', [])
            formatted_events = []
            
            for event in events:
                start = event['start'].get('dateTime', event['start'].get('date'))
                formatted_events.append({
                    'summary': event.get('summary', 'Sin título'),
                    'start': start,
                    'description': event.get('description', ''),
                    'location': event.get('location', '')
                })
            
            logger.info(f"Obtenidos {len(formatted_events)} eventos de Google Calendar.")
            return formatted_events
        except Exception as e:
            logger.error(f"Error obteniendo eventos: {e}")
            return []