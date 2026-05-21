import time
import json
import random
from awscrt import mqtt
from awsiot import mqtt_connection_builder

ENDPOINT  = "a3om380a1rby24-ats.iot.ap-south-1.amazonaws.com"
CLIENT_ID = "machine-001"
CERT      = "machine-001.cert.pem"
KEY       = "machine-001.private.key"
ROOT_CA   = "root-CA.crt"
TOPIC     = "factory/machine-001/sensors"

mqtt_connection = mqtt_connection_builder.mtls_from_path(
    endpoint=ENDPOINT,
    cert_filepath=CERT,
    pri_key_filepath=KEY,
    ca_filepath=ROOT_CA,
    client_id=CLIENT_ID,
    clean_session=False,
    keep_alive_secs=30
)

print("Connecting to AWS IoT Core...")
connect_future = mqtt_connection.connect()
connect_future.result()
print("Connected! Sending sensor data every 5 seconds...")
print("-" * 50)

while True:
    temperature = round(random.uniform(60, 95), 2)
    vibration   = round(random.uniform(0.1, 2.5), 3)

    if temperature > 88:
        status = "CRITICAL"
    elif temperature > 78:
        status = "WARNING"
    else:
        status = "NORMAL"

    payload = {
        "machine_id":  "machine-001",
        "temperature": temperature,
        "vibration":   vibration,
        "status":      status,
        "timestamp":   int(time.time())
    }

    mqtt_connection.publish(
        topic=TOPIC,
        payload=json.dumps(payload),
        qos=mqtt.QoS.AT_LEAST_ONCE
    )

    print(f"Sent → temp={temperature}°C  vibration={vibration}  status={status}")
    time.sleep(5)
