from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from database import engine, get_db
import models, mqtt_handler

# 1. This line automatically creates the MySQL tables when the app starts
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Vish's IoT Sensor API")

# 2. CORS Middleware: Crucial so your React app (Port 5173) can talk to FastAPI (Port 8000)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# 3. Startup Event: This starts the MQTT listener in the background
@app.on_event("startup")
def startup_event():
    try:
        mqtt_handler.start_mqtt()
        print("✅ MQTT Listener started successfully.")
    except Exception as e:
        print(f"❌ MQTT Listener failed: {e}")

# 4. API Endpoints for your React Dashboard
@app.get("/latest-readings")
def get_latest(db: Session = Depends(get_db)):
    # Returns the 10 most recent sensor messages
    return db.query(models.SensorData).order_by(models.SensorData.timestamp.desc()).limit(10).all()

@app.get("/alerts")
def get_alerts(db: Session = Depends(get_db)):
    # Returns all threshold breach alerts
    return db.query(models.Alert).order_by(models.Alert.timestamp.desc()).all()

@app.get("/raw-data")
def get_raw_data(db: Session = Depends(get_db)):
    # Returns all data for the Raw Data table view
    return db.query(models.SensorData).all()