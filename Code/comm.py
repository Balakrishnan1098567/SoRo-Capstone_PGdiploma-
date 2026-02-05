import paho.mqtt.client as mqtt

# Callback function when connecting to the broker
def on_connect(client, userdata, flags, rc):
    print(f"Connected with result code {rc}")
    client.subscribe("bala")

# Callback function when receiving a message
def on_message(client, userdata, msg):
    print(f"Received message on topic {msg.topic}: {msg.payload.decode()}")
    
# Create an MQTT client instance
client = mqtt.Client()

# Assign the callback functions
client.on_connect = on_connect
client.on_message = on_message

# Connect to the broker
client.connect("localhost", 1883, 60)

print("Listening forever")

# Start the network loop
try:
    client.loop_forever()
except KeyboardInterrupt:
    print("Stopped by user")


