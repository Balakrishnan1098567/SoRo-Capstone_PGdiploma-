import time
import RPi.GPIO as GPIO

GPIO.setmode(GPIO.BCM)

GPIO.setup(27,GPIO.OUT)
GPIO.setup(22,GPIO.OUT)
GPIO.setup(23,GPIO.OUT)
GPIO.setup(24,GPIO.OUT)
'''FORWARD'''
GPIO.output(27,1)
GPIO.output(22,0)

GPIO.output(23,1)
GPIO.output(24,0)
'''REVERSE'''
time.sleep(5)
GPIO.output(27,0)
GPIO.output(22,1)
GPIO.output(23,0)
GPIO.output(24,1)
'''LEFT'''
time.sleep(5)
GPIO.output(27,1)
GPIO.output(22,0)
GPIO.output(23,0)
GPIO.output(24,1)
'''RIGHT'''
time.sleep(5)
GPIO.output(27,0)
GPIO.output(22,1)
GPIO.output(23,1)
GPIO.output(24,0)
'''STOP'''
time.sleep(5)
GPIO.output(27,0)
GPIO.output(22,0)
GPIO.output(23,0)
GPIO.output(24,0)
