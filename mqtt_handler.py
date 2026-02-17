import paho.mqtt.client as mqtt
import json
import threading
from database import SessionLocal
from models import SensorData, Alert

# 1. Define Thresholds as per Assessment Task
THRESHOLDS = {
    "temperature": 50.0,
    "humidity": 80.0,
    "voltage": 240.0,
    "current": 15.0,
    "pressure": 1050.0
}

# Subscribing to 10 topics as requested (sensor/topic1 to sensor/topic10)
TOPICS = [f"sensor/topic{i}" for i in range(1, 11)]

def process_message(topic, payload):
    """
    Handles incoming JSON, stores raw data, and checks thresholds.
    """
    db = SessionLocal()
    try:
        data = json.loads(payload)
        
        # Create Raw Data Record
        new_reading = SensorData(
            topic=topic,
            temperature=data.get("temperature"),
            humidity=data.get("humidity"),
            voltage=data.get("voltage"),
            current=data.get("current"),
            pressure=data.get("pressure")
        )
        db.add(new_reading)
        db.commit()
        db.refresh(new_reading)

        # Threshold Validation Logic
        for key, limit in THRESHOLDS.items():
            actual_val = data.get(key)
            if actual_val is not None and actual_val > limit:
                # Log the event as an alert in the alerts table
                new_alert = Alert(
                    topic=topic,
                    violated_key=key,
                    actual_value=float(actual_val),
                    threshold_value=float(limit)
                )
                db.add(new_alert)
                print(f"⚠️ ALERT: {key} breached on {topic}! Value: {actual_val}")
        
        db.commit()
    except Exception as e:
        print(f"Error processing MQTT message: {e}")
    finally:
        db.close()

def on_connect(client, userdata, flags, rc):
    if rc == 0:
        print("Connected to MQTT Broker!")
        for topic in TOPICS:
            client.subscribe(topic)
    else:
        print(f"Failed to connect, return code {rc}")

def on_message(client, userdata, msg):
    # Run processing in a separate thread to keep the MQTT loop fast
    threading.Thread(target=process_message, args=(msg.topic, msg.payload.decode())).start()

def start_mqtt():
    """
    Initializes the MQTT client and starts the loop.
    """
    client = mqtt.Client()
    client.on_connect = on_connect
    client.on_message = on_message
    
    try:
        # Connect to local Mosquitto broker
        client.connect("mosquitto", 1883, 60)
        client.loop_start()
    except Exception as e:
        print(f"MQTT Connection Error: {e}")