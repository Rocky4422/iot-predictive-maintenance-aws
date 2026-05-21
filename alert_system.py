import boto3
import random
import time

sns = boto3.client('sns', region_name='ap-south-1')

topic = sns.create_topic(Name='MachineAlerts')
TOPIC_ARN = topic['TopicArn']
print(f"Topic created: {TOPIC_ARN}")

sns.subscribe(
    TopicArn=TOPIC_ARN,
    Protocol='email',
    Endpoint='boinirakesh220@gmail.com'
)
print("Subscription sent to boinirakesh220@gmail.com")
print("CHECK YOUR EMAIL and click Confirm Subscription!")
print("Waiting 30 seconds for you to confirm...")
time.sleep(30)

print("\nNow monitoring machine for anomalies...")
print("-" * 50)

while True:
    temperature = round(random.uniform(60, 95), 2)
    vibration   = round(random.uniform(0.1, 2.5), 3)

    print(f"Checking → temp={temperature}°C  vibration={vibration}")

    if temperature > 88:
        print("CRITICAL ALERT! Sending email...")
        sns.publish(
            TopicArn=TOPIC_ARN,
            Subject='CRITICAL: Machine-001 Overheating!',
            Message=f'''
MACHINE ALERT - Immediate Action Required!

Machine ID  : machine-001
Temperature : {temperature}°C  (CRITICAL - above 88°C)
Vibration   : {vibration} m/s2
Time        : {time.strftime('%Y-%m-%d %H:%M:%S')}

ACTION REQUIRED: Check machine immediately!
            '''
        )
        print("Email alert sent!")

    time.sleep(5)
