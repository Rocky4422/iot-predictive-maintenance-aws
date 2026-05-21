import json
import random
import time

print("Sensor started! Sending data every 5 seconds...")
print("Press Ctrl+C to stop")
print("-" * 40)

while True:
    temperature = round(random.uniform(60, 95), 2)
    vibration   = round(random.uniform(0.1, 2.5), 3)

    if temperature > 88:
        status = "CRITICAL"
    elif temperature > 78:
        status = "WARNING"
    else:
        status = "NORMAL"

    data = {
        "machine_id":  "machine-001",
        "temperature": temperature,
        "vibration":   vibration,
        "status":      status,
        "timestamp":   int(time.time())
    }

    print(json.dumps(data, indent=2))
    print("-" * 40)
    time.sleep(5)