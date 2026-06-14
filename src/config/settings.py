import os
from dotenv import load_dotenv

load_dotenv()


class MqttSettings:
    host: str     = os.getenv("MQTT_HOST", "localhost")
    port: int     = int(os.getenv("MQTT_PORT", "1883"))
    user: str     = os.getenv("MQTT_USER", "")
    password: str = os.getenv("MQTT_PASS", "")


class SimSettings:
    publish_interval_s: int  = int(os.getenv("PUBLISH_INTERVAL_S", "5"))
    health_interval_s: int   = int(os.getenv("HEALTH_INTERVAL_S", "60"))
    log_level: str           = os.getenv("LOG_LEVEL", "INFO")


mqtt     = MqttSettings()
sim      = SimSettings()