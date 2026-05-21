import boto3
import time
import random

client = boto3.client('timestream-write', region_name='ap-south-1')

try:
    client.create_database(DatabaseName='FactoryDB')
    print("Database created!")
except:
    print("Database already exists")

try:
    client.create_table(
        DatabaseName='FactoryDB',
        TableName='SensorData',
        RetentionProperties={
            'MemoryStoreRetentionPeriodInHours': 24,
            'MagneticStoreRetentionPeriodInDays': 7
        }
    )
    print("Table created!")
except:
    print("Table already exists")

print("Storing sensor data to Timestream every 5 seconds...")

while True:
    temperature = round(random.uniform(60, 95), 2)
    vibration   = round(random.uniform(0.1, 2.5), 3)
    status      = "CRITICAL" if temperature > 88 else "WARNING" if temperature > 78 else "NORMAL"
    current_time = str(int(time.time() * 1000))

    client.write_records(
        DatabaseName='FactoryDB',
        TableName='SensorData',
        Records=[
            {
                'Time': current_time,
                'Dimensions': [
                    {'Name': 'machine_id', 'Value': 'machine-001'},
                    {'Name': 'status', 'Value': status}
                ],
                'MeasureName': 'temperature',
                'MeasureValue': str(temperature),
                'MeasureValueType': 'DOUBLE'
            },
            {
                'Time': current_time,
                'Dimensions': [
                    {'Name': 'machine_id', 'Value': 'machine-001'},
                    {'Name': 'status', 'Value': status}
                ],
                'MeasureName': 'vibration',
                'MeasureValue': str(vibration),
                'MeasureValueType': 'DOUBLE'
            }
        ]
    )
    print(f"Stored → temp={temperature}°C  vibration={vibration}  status={status}")
    time.sleep(5)
