import time
import psutil
import requests
import json

# Dapr ka URL (Dapr sidecar port 3500 par chal raha hai)
# Hum "system-pubsub" component aur "monitor" topic use kar rahe hain
DAPR_URL = "http://localhost:3500/v1.0/publish/system-pubsub/monitor"

def monitor_system():
    print("--- AI Monitoring Agent Started ---")
    print("Press Ctrl+C to stop")
    
    while True:
        try:
            # 1. CPU aur RAM ka data nikalna
            cpu_usage = psutil.cpu_percent(interval=1)
            ram_usage = psutil.virtual_memory().percent

            # 2. Data ka plastic (JSON) banana
            payload = {
                "cpu": cpu_usage,
                "ram": ram_usage,
                "status": "CRITICAL" if cpu_usage > 80 or ram_usage > 80 else "HEALTHY",
                "timestamp": time.strftime("%Y-%m-%d %H:%M:%S")
            }

            # 3. Dapr ko message bhejna
            response = requests.post(DAPR_URL, json=payload)

            if response.status_code == 204 or response.status_code == 200:
                print(f"[{payload['timestamp']}] Sent to Dapr: CPU: {cpu_usage}% | RAM: {ram_usage}% | Status: {payload['status']}")
            else:
                print(f"Failed to send: {response.status_code} - {response.text}")

        except Exception as e:
            print(f"Error: {e}")

        # 4. Har 5 second baad check karega
        time.sleep(5)

if __name__ == "__main__":
    monitor_system()