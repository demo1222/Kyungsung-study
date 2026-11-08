import paho.mqtt.client as mqtt

BROKER = "127.0.0.1"
PORT = 1883
COMMAND_TOPIC = "coldroom01/fan/command"


def on_connect(client, userdata, flags, reason_code, properties):
    print("Actuator connected. Reason code:", reason_code)
    client.subscribe(COMMAND_TOPIC)
    print("Listening to:", COMMAND_TOPIC)


def on_message(client, userdata, msg):
    command = msg.payload.decode("utf-8")
    print("Received command:", command)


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

print("Virtual fan actuator started")

try:
    client.loop_forever()

except KeyboardInterrupt:
    print("Actuator stopped by user")

finally:
    client.disconnect()
