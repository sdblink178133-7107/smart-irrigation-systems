from flask import Flask, request, jsonify, render_template
from datetime import datetime
import threading

app = Flask(__name__)

# =========================================================
# LATEST SENSOR DATA
# =========================================================

sensor_data = {
    "soilMoisture": 0,
    "waterLevel": 0,
    "waterLevelRaw": 0,
    "rain": 0,
    "temperature": 0.0,
    "humidity": 0.0,
    "plantSignal": 0,
    "plantSignalRaw": 0,
    "pump": "OFF",
    "mode": "MONITORING",
    "lastUpdate": "Waiting for ESP32..."
}

data_lock = threading.Lock()


# =========================================================
# HOME PAGE
# =========================================================

@app.route("/")
def index():
    return render_template("index.html")


# =========================================================
# ESP32 SENDS SENSOR DATA HERE
# =========================================================

@app.route("/data", methods=["POST"])
def receive_data():

    global sensor_data

    try:

        data = request.get_json(silent=True)

        if not data:
            return jsonify({
                "status": "error",
                "message": "No JSON data received"
            }), 400

        with data_lock:

            sensor_data["soilMoisture"] = int(
                data.get("soilMoisture", 0)
            )

            sensor_data["waterLevel"] = int(
                data.get("waterLevel", 0)
            )

            sensor_data["waterLevelRaw"] = int(
                data.get("waterLevelRaw", 0)
            )

            sensor_data["rain"] = int(
                data.get("rain", 0)
            )

            sensor_data["temperature"] = float(
                data.get("temperature", 0)
            )

            sensor_data["humidity"] = float(
                data.get("humidity", 0)
            )

            sensor_data["plantSignal"] = int(
                data.get("plantSignal", 0)
            )

            sensor_data["plantSignalRaw"] = int(
                data.get("plantSignalRaw", 0)
            )

            sensor_data["pump"] = str(
                data.get("pump", "OFF")
            )

            sensor_data["mode"] = str(
                data.get("mode", "MONITORING")
            )

            sensor_data["lastUpdate"] = (
                datetime.now().strftime("%H:%M:%S")
            )

        # =================================================
        # DISPLAY DATA IN SERVER LOG
        # =================================================

        print()
        print("========================================")
        print("       DATA RECEIVED FROM ESP32")
        print("========================================")

        print(
            "Soil Moisture : "
            + str(sensor_data["soilMoisture"])
            + "%"
        )

        print(
            "Water Level   : "
            + str(sensor_data["waterLevel"])
            + "%"
        )

        print(
            "Water Raw     : "
            + str(sensor_data["waterLevelRaw"])
        )

        print(
            "Rain          : "
            + str(sensor_data["rain"])
            + "%"
        )

        print(
            "Temperature   : "
            + str(sensor_data["temperature"])
            + " °C"
        )

        print(
            "Humidity      : "
            + str(sensor_data["humidity"])
            + "%"
        )

        print(
            "Plant Signal  : "
            + str(sensor_data["plantSignal"])
            + "%"
        )

        print(
            "Plant Raw     : "
            + str(sensor_data["plantSignalRaw"])
        )

        print(
            "Pump          : "
            + str(sensor_data["pump"])
        )

        print(
            "Mode          : "
            + str(sensor_data["mode"])
        )

        print(
            "Last Update   : "
            + str(sensor_data["lastUpdate"])
        )

        print("========================================")
        print()

        return jsonify({
            "status": "success",
            "message": "Data received"
        })

    except Exception as e:

        print("ERROR:", e)

        return jsonify({
            "status": "error",
            "message": str(e)
        }), 500


# =========================================================
# WEBSITE GETS LIVE DATA HERE
# =========================================================

@app.route("/api/data", methods=["GET"])
def get_data():

    with data_lock:
        return jsonify(sensor_data)


# =========================================================
# SERVER HEALTH CHECK
# =========================================================

@app.route("/health", methods=["GET"])
def health():

    return jsonify({
        "status": "online",
        "message": "Smart Irrigation Server is running"
    })


# =========================================================
# START SERVER
# =========================================================

if __name__ == "__main__":

    print()
    print("==============================================")
    print("        SMART IRRIGATION SYSTEM")
    print("        FLASK CLOUD SERVER")
    print("==============================================")
    print()
    print("Server starting...")
    print()
    print("Dashboard route:")
    print("/")
    print()
    print("ESP32 data route:")
    print("/data")
    print()
    print("Live data route:")
    print("/api/data")
    print()
    print("Health check:")
    print("/health")
    print()
    print("Waiting for ESP32 data...")
    print("==============================================")
    print()

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=False,
        threaded=True
    )