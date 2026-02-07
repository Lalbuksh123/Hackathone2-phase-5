import time
import httpx
import psutil
import os

# Dapr settings 
dapr_port = os.getenv("DAPR_HTTP_PORT", "3500")
# localhost ki jagah 127.0.0.1 use karein Windows par
DAPR_URL = f"http://127.0.0.1:{dapr_port}/v1.0/publish/system-pubsub/system-alerts"

def monitor_and_alert():
    print("---  ARSALAN'S ADVANCED AI AGENT (Phase 5) ---")
    print(f"Connecting to Dapr on port: {dapr_port}")
    
    # --- ZAROORI: Dapr ko start hone ka waqt dein ---
    print("Waiting 5 seconds for Dapr sidecar to warm up...")
    time.sleep(5)
    
    while True:
        cpu = psutil.cpu_percent(interval=1)
        ram = psutil.virtual_memory().percent
        
        status = "CRITICAL" if cpu > 80 or ram > 80 else "HEALTHY"
        print(f"Checking: CPU: {cpu}% | RAM: {ram}% | Status: {status}")
        
        alert_data = {
            "metric": "system_stats", 
            "cpu": cpu, 
            "ram": ram, 
            "status": status
        }
        
        try:
            # Timeout None kar diya taake crash na ho
            response = httpx.post(DAPR_URL, json=alert_data, timeout=None)
            if response.status_code == 204 or response.status_code == 200:
                print("✅ DATA SENT TO REDPANDA!")
            else:
                print(f"⚠️ Dapr Response: {response.status_code}")
        except Exception as e:
            print(f"❌ Connection waiting... (Kafka might be booting up)")
        
        time.sleep(10)

if __name__ == "__main__":
    monitor_and_alert()