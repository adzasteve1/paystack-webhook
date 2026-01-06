from flask import Flask, request
import json
import os

app = Flask(__name__)

PREMIUM_FILE = "premium_devices.json"

@app.route("/paystack_webhook", methods=["POST"])
def paystack_webhook():
    data = request.json

    if not data:
        return "No data", 400

    if data.get("event") == "charge.success":
        metadata = data["data"].get("metadata", {})
        device_id = metadata.get("device_id")

        if not device_id:
            return "No device_id", 400

        if os.path.exists(PREMIUM_FILE):
            with open(PREMIUM_FILE, "r") as f:
                devices = json.load(f)
        else:
            devices = {}

        if device_id in devices:
            return "Already activated", 200

        devices[device_id] = True

        with open(PREMIUM_FILE, "w") as f:
            json.dump(devices, f)

        print(f"Activated device: {device_id}")
        return "OK", 200

    return "Ignored", 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
