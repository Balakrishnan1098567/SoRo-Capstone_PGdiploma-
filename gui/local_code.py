'''import paho.mqtt.publish as publish

mqtt_broker_address = "10.0.0.19"
mqtt_channel = "your/command/channel"
https://www.youtube.com/watch?v=GoXx3yFVVaU
message = "hello Awesomeness"

publish.single(mqtt_channel. message. hostname = mqtt_broker_address)'''

import paho.mqtt.publish as publish
mqtt_broker_address = "192.168.71.239"
mqtt_channel = "bala"
def frwrd():
    
    message = "forward"
    publish.single(mqtt_channel, message, hostname=mqtt_broker_address)
 
def bkwrd():
    
    message = "backward" 
    publish.single(mqtt_channel, message, hostname=mqtt_broker_address)

def lft():
    
    message = "left"
    publish.single(mqtt_channel, message, hostname=mqtt_broker_address)

def ryt():
    
    message = "right"
    publish.single(mqtt_channel, message, hostname=mqtt_broker_address)
    
def clawClose():
    
    message = "clawClose"
    publish.single(mqtt_channel, message, hostname=mqtt_broker_address)
    
def clawOpen():
    
    message = "clawOpen"
    publish.single(mqtt_channel, message, hostname=mqtt_broker_address)
    
    
#publish.single(mqtt_channel, message1, hostname=mqtt_broker_address)
'''

import paho.mqtt.client as mqtt
#import json

client = mqtt.Client()
client.connect("broker.hivemq.com", 1883,60)

commands = "forward;stop;reverse"
client.publish("bala", commands)

client.disconnect()
'''
'''
import paho.mqtt.client as mqtt
import json

# Define callback functions using the latest API version
def on_connect(client, userdata, flags, rc):
    if rc == 0:
        print("Connected successfully")
    else:
        print("Connect failed with code", rc)

def on_publish(client, userdata, mid):
    print("Message Published")

# Create an MQTT client instance
client = mqtt.Client()

# Assign callback functions
client.on_connect = on_connect
client.on_publish = on_publish

# Connect to the broker
client.connect("broker.hivemq.com", 1883, 60)

# Start the loop
client.loop_start()

# Prepare the JSON message and publish it
commands = {"commands": ["forward", "stop", "reverse"]}
client.publish("bala", json.dumps(commands))

# Stop the loop and disconnect from the broker
client.loop_stop()
client.disconnect()
'''
