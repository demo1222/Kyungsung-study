import paho.mqtt.client as mqtt
import json
import random
import time

BROKER = "127.0.0.1"
PORT = 1883
TOPIC = "coldroom01/temperature"

client = mqtt.Client(
    mqtt.CallbackAPIVersion.VERSION2
)

client.connect(
    BROKER,
    PORT,
    keepalive=60
)

client.loop_start()

print("Virtual temperature sensor started")
print("Publishing to:", TOPIC)

try:
    while True:
        temperature = round(
            random.uniform(5.0, 11.0),
            1
        )

        sensor_data = {
            "device": "coldroom01",
            "temperature": temperature
        }

        payload = json.dumps(sensor_data)

        client.publish(
            TOPIC,
            payload,
            qos=0
        )

        print("Published:", payload)
        time.sleep(2)

except KeyboardInterrupt:
    print("Sensor stopped by user")

finally:
    client.loop_stop()
    client.disconnect()
