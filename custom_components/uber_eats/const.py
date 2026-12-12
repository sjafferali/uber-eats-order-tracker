from __future__ import annotations

DOMAIN = "uber_eats"

# User input field
CONF_COOKIE = "cookie"
CONF_ACCOUNT_NAME = "account_name"
CONF_TIME_ZONE = "time_zone"

# Internal storage keys (parsed from cookie)
CONF_SID = "sid"
CONF_SESSION_ID = "session_id"
CONF_FULL_COOKIE = "full_cookie"  # Full cookie string for APIs that need it

# TTS notification settings (stored in config entry options, managed via panel UI)
CONF_TTS_ENABLED = "tts_enabled"
CONF_TTS_ENTITY_ID = "tts_entity_id"
CONF_TTS_MEDIA_PLAYERS = "tts_media_players"
CONF_TTS_MESSAGE_PREFIX = "tts_message_prefix"
CONF_TTS_VOLUME = "tts_volume"
CONF_TTS_MEDIA_PLAYER_VOLUMES = "tts_media_player_volumes"  # dict {entity_id: float}
CONF_TTS_MEDIA_PLAYER_SETTINGS = "tts_media_player_settings"  # dict {entity_id: {cache, language, options}}
CONF_TTS_CACHE = "tts_cache"
CONF_TTS_LANGUAGE = "tts_language"
CONF_TTS_OPTIONS = "tts_options"  # dict e.g. {"voice": "en_US-trump-high"}
CONF_TTS_INTERVAL_ENABLED = "tts_interval_enabled"
CONF_TTS_INTERVAL_MINUTES = "tts_interval_minutes"
DEFAULT_TTS_MESSAGE_PREFIX = "Message from Uber Eats"
DEFAULT_TTS_VOLUME = 0.5
DEFAULT_TTS_INTERVAL_MINUTES = 10

# Driver nearby action: trigger automation when within distance (UI-controlled)
CONF_DRIVER_NEARBY_AUTOMATION_ENABLED = "driver_nearby_automation_enabled"
CONF_DRIVER_NEARBY_AUTOMATION_ENTITY = "driver_nearby_automation_entity"
CONF_DRIVER_NEARBY_DISTANCE_FEET = "driver_nearby_distance_feet"
DEFAULT_DRIVER_NEARBY_DISTANCE_FEET = 200

# Uber Eats and Postmates are the same web app on different hosts. A session
# cookie from one host is not accepted by the other, so each config entry
# records which service it belongs to.
CONF_SERVICE = "service"
SERVICE_UBER_EATS = "uber_eats"
SERVICE_POSTMATES = "postmates"
DEFAULT_SERVICE = SERVICE_UBER_EATS  # Entries created before Postmates support

SERVICES = {
    SERVICE_UBER_EATS: {
        "name": "Uber Eats",
        "site": "ubereats.com",
        "base_url": "https://www.ubereats.com",
    },
    SERVICE_POSTMATES: {
        "name": "Postmates",
        "site": "postmates.com",
        # www.postmates.com answers with a 301, which turns the POST into a GET.
        "base_url": "https://postmates.com",
    },
}

_PATH_ACTIVE_ORDERS = "/api/getActiveOrdersV1"
_PATH_PAST_ORDERS = "/_p/api/getPastOrdersV1"
_PATH_GET_USER = "/_p/api/getUserV1"


def normalize_service(service: str | None) -> str:
    """Return a known service key, falling back to Uber Eats."""
    return service if service in SERVICES else DEFAULT_SERVICE


def service_name(service: str | None) -> str:
    """Return the display name of a service."""
    return SERVICES[normalize_service(service)]["name"]


def service_site(service: str | None) -> str:
    """Return the website a service's cookie comes from."""
    return SERVICES[normalize_service(service)]["site"]


def default_tts_prefix(service: str | None) -> str:
    """Return the default TTS message prefix for a service."""
    return f"Message from {service_name(service)}"


def _endpoint(service: str | None, path: str) -> str:
    return SERVICES[normalize_service(service)]["base_url"] + path


def endpoint_active_orders(service: str | None) -> str:
    return _endpoint(service, _PATH_ACTIVE_ORDERS)


def endpoint_past_orders(service: str | None) -> str:
    return _endpoint(service, _PATH_PAST_ORDERS)


def endpoint_get_user(service: str | None) -> str:
    return _endpoint(service, _PATH_GET_USER)


HEADERS_TEMPLATE = {
    "Content-Type": "application/json",
    "X-CSRF-Token": "x",
    # Uber rejects non-browser clients on /_p/api (getUserV1 returns 403).
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/155.0.0.0 Safari/537.36"
    ),
}
