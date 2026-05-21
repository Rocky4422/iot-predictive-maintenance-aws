import boto3
import time
import random
import csv
import os

# Save to local CSV file (always works, no cost)
CSV_FILE = 'sensor_data.csv'

if not os.path.exists(CSV_FILE):
    with open(CSV_FILE, 'w') as f:
        writer = csv.writer(f)
        writer.writerow(['timestamp', 'machine_id', 'temperature', 'vibration', 'status'])

print("Storing sensor data to CSV file...")
print("-" * 50)

while True:
    temperature = round(random.uniform(60, 95), 2)
    vibration   = round(random.uniform(0.1, 2.5), 3)
    status      = "CRITICAL" if temperature > 88 else "WARNING" if temperature > 78 else "NORMAL"
    timestamp   = time.strftime('%Y-%m-%d %H:%M:%S')

    with open(CSV_FILE, 'a') as f:
        writer = csv.writer(f)
        writer.writerow([timestamp, 'machine-001', temperature, vibration, status])

    print(f"Stored → {timestamp} | temp={temperature}°C | vibration={vibration} | status={status}")
    time.sleep(5)
