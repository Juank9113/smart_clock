import logging
from datetime import datetime, timezone

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

from config.paths import CREDENTIALS_FILE, TOKEN_FILE
from config.settings import SCOPES

logger = logging.getLogger(__name__)


class GoogleCalendarIntegration:
    """Integración con la API de Google Calendar."""

    def __init__(self):
        self.service = None
        self._authenticate()

    def _authenticate(self):
        """Maneja el flujo de autenticación de Google."""
        creds = None

        if TOKEN_FILE.exists():
            try:
                creds = Credentials.from_authorized_user_file(str(TOKEN_FILE), SCOPES)
            except (OSError, ValueError) as e:
                logger.error(f"Error cargando token: {e}")
                creds = None

        if not creds or not creds.valid:
            if creds and creds.expired and creds.refresh_token:
                try:
                    creds.refresh(Request())
                    logger.info("Token renovado exitosamente.")
                except (OSError, ValueError) as e:
                    logger.error(f"Error renovando token: {e}")
                    creds = None

            if not creds:
                try:
                    flow = InstalledAppFlow.from_client_secrets_file(
                        str(CREDENTIALS_FILE), SCOPES
                    )
                    creds = flow.run_local_server(port=0)
                    with open(TOKEN_FILE, "w", encoding="utf-8") as token:
                        token.write(creds.to_json())
                    logger.info("Autenticación exitosa. Token guardado.")
                except (OSError, ValueError) as e:
                    logger.error(f"Error en flujo de autenticación: {e}")
                    return

        try:
            self.service = build("calendar", "v3", credentials=creds)
            logger.info("Servicio de Google Calendar inicializado.")
        except (OSError, ValueError) as e:
            logger.error(f"Error construyendo servicio de Calendar: {e}")

    def get_upcoming_events(self, max_results: int = 10) -> list[dict]:
        """Obtiene los próximos eventos del calendario principal."""
        if not self.service:
            logger.warning("Servicio de Calendar no inicializado.")
            return []

        try:
            # CORRECCIÓN DTZ003: Usar datetime.now(timezone.utc) en lugar de utcnow()
            now = datetime.now(timezone.utc).isoformat()
            events_result = (
                self.service.events()
                .list(
                    calendarId="primary",
                    timeMin=now,
                    maxResults=max_results,
                    singleEvents=True,
                    orderBy="startTime",
                )
                .execute()
            )

            events = events_result.get("items", [])
            formatted_events = []

            for event in events:
                start = event["start"].get("dateTime", event["start"].get("date"))
                formatted_events.append(
                    {
                        "title": event.get("summary", "Sin título"),
                        "start": start,
                        "description": event.get("description", ""),
                    }
                )

            logger.info(
                f"Obtenidos {len(formatted_events)} eventos de Google Calendar."
            )
            return formatted_events
        except (OSError, ValueError) as e:
            logger.error(f"Error obteniendo eventos: {e}")
            return []
