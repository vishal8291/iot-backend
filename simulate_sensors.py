import paho.mqtt.client as mqtt
import json
import time
import random

# Use localhost since Mosquitto is running in your Docker/Native setup
BROKER = "localhost" 
PORT = 1883
# Requirement: Subscribe to 5–10 MQTT topics
TOPICS = [f"sensor/topic{i}" for i in range(1, 11)] 

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.connect(BROKER, PORT)

print("🚀 IoT Simulator Started. Sending data to 10 topics...")

while True:
    for topic in TOPICS:
        # Requirement: JSON with 5 key-value sensor parameters
        data = {
            "temperature": round(random.uniform(20, 60), 2),
            "humidity": round(random.uniform(30, 90), 2),
            "voltage": round(random.uniform(210, 240), 2),
            "current": round(random.uniform(1, 15), 2),
            "pressure": round(random.uniform(900, 1100), 2)
        }
        client.publish(topic, json.dumps(data))
        print(f"📡 Sent to {topic}: {data}")
    
    time.sleep(10) # Sends a batch every 2 seconds