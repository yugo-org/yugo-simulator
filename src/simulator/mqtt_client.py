import logging
import paho.mqtt.client as mqtt

from src.config import settings

logger = logging.getLogger(__name__)


class MqttClient:
    """
    Thin wrapper around paho-mqtt.
    Handles connect, reconnect, and publish.
    """

    def __init__(self, client_id: str):
        self._client = mqtt.Client(
            client_id=client_id,
            callback_api_version=mqtt.CallbackAPIVersion.VERSION2,
        )
        self._client.username_pw_set(settings.mqtt.user, settings.mqtt.password)
        self._client.on_connect    = self._on_connect
        self._client.on_disconnect = self._on_disconnect

    def connect(self) -> None:
        logger.info(
            "Connecting to MQTT broker %s:%s",
            settings.mqtt.host,
            settings.mqtt.port,
        )
        self._client.connect(settings.mqtt.host, settings.mqtt.port, keepalive=60)
        self._client.loop_start()

    def publish(self, topic: str, payload: str) -> None:
        result = self._client.publish(topic, payload, qos=1)
        if result.rc != mqtt.MQTT_ERR_SUCCESS:
            logger.warning("Publish failed on topic %s — rc=%s", topic, result.rc)

    def disconnect(self) -> None:
        self._client.loop_stop()
        self._client.disconnect()

    def _on_connect(self, client, userdata, flags, reason_code, properties) -> None:
        if reason_code == 0:
            logger.info("MQTT connected")
        else:
            logger.error("MQTT connection refused — reason code: %s", reason_code)

    def _on_disconnect(self, client, userdata, flags, reason_code, properties) -> None:
        if reason_code != 0:
            logger.warning("MQTT disconnected unexpectedly — will auto-reconnect")