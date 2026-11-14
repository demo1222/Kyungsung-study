import paho.mqtt.client as mqtt
import sqlite3
import json
from datetime import datetime

BROKER = "127.0.0.1"
PORT = 1883
SENSOR_TOPIC = "coldroom01/temperature"
COMMAND_TOPIC = "coldroom01/fan/command"
THRESHOLD = 8.0

conn = sqlite3.connect("edge_data.db")
cursor = conn.cursor()

# Task 1: Create the readings table
cursor.execute("""
CREATE TABLE IF NOT EXISTS readings (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    timestamp TEXT NOT NULL,
    device TEXT NOT NULL,
    temperature REAL NOT NULL,
    event TEXT NOT NULL
)
""")
conn.commit()


# Task 2: Subscribe inside on_connect()
def on_connect(client, userdata, flags, reason_code, properties):
    print("Connected to MQTT broker. Reason code:", reason_code)
    client.subscribe(SENSOR_TOPIC)
    print("Subscribed to:", SENSOR_TOPIC)


# Task 3: Decode JSON inside on_message()
def on_message(client, userdata, msg):
    try:
        payload = msg.payload.decode("utf-8")
        data = json.loads(payload)
        device = data["device"]
        temperature = float(data["temperature"])
        timestamp = datetime.now().isoformat(timespec="seconds")

        # Task 4: Write the threshold rule
        if temperature > THRESHOLD:
            event = "HIGH"
            command = "FAN ON"
        else:
            event = "NORMAL"
            command = "FAN OFF"

        # Task 5: INSERT the result into SQLite
        cursor.execute(
            """
            INSERT INTO readings
            (timestamp, device, temperature, event)
            VALUES (?, ?, ?, ?)
            """,
            (timestamp, device, temperature, event)
        )
        conn.commit()

        # Task 6: Publish FAN ON / FAN OFF
        client.publish(COMMAND_TOPIC, command, qos=0)

        print(timestamp, "|", device, "|", temperature, "|", event, "|", command)

    except (KeyError, ValueError, json.JSONDecodeError) as error:
        print("Invalid sensor message:", error)
    except sqlite3.Error as error:
        print("SQLite error:", error)


client = mqtt.Client(
    mqtt.CallbackAPIVersion.VERSION2
)
client.on_connect = on_connect
client.on_message = on_message

client.connect(
    BROKER,
    PORT,
    keepalive=60
)

print("Edge gateway started")
print("Local database: edge_data.db")

try:
    client.loop_forever()

except KeyboardInterrupt:
    print("Gateway stopped by user")

finally:
    client.disconnect()
    conn.close()
