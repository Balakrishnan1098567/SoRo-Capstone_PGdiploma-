import time
import board
import busio
import adafruit_ads1x15.ads1115 as ADS
from adafruit_ads1x15.analog_in import AnalogIn

i2c = busio.I2C(board.SCL,board.SDA)

ads = ADS.ADS1115(i2c)
ads.gain = 1
chan = AnalogIn(ads,ADS.P0)
while True:
    #     fsrResistance = 50000 - chan.voltage
    #     fsrResistance *=10000
    #     fsrResistance /=(chan.voltage+0.0001)	
    #     fsrConductance = 1000000
    #     fsrConductance/=(fsrResistance+0.0001)
    #     fsrForce = fsrConductance/80
    #	  force = ((5-chan.voltage)*10)/(chan.voltage+0.001)
    force = (((-0.015+chan.voltage)*3)/0.676)
    print(f"force:{force} kg")
    time.sleep
