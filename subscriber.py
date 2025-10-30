import paho.mqtt.client as mqtt

MQTT_BROKER = "test.mosquitto.org"
TOPIC = "iot/chatroom"

def on_connect(client, userdata, flags, rc):
    print("✅ Connected to MQTT Broker")
    client.subscribe(TOPIC)

def on_message(client, userdata, msg):
    print(f"💬 Message Received: {msg.payload.decode()}")

client = mqtt.Client()
client.on_connect = on_connect
client.on_message = on_message

print("🚀 IoT Chat Subscriber Listening...")
client.connect(MQTT_BROKER, 1883, 60)
client.loop_forever()
