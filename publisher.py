import paho.mqtt.publish as publish

MQTT_BROKER = "test.mosquitto.org"
TOPIC = "iot/chatroom"

print("🚀 IoT Chat Publisher Started")
print("Type a message and press Enter (Ctrl+C to exit)\n")

while True:
    msg = input("You: ")
    if msg.strip() == "":
        continue
    publish.single(TOPIC, msg, hostname=MQTT_BROKER)
    print("✅ Message sent!")
