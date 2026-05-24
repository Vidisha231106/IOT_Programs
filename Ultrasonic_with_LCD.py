#Overcomplicated

import RPi.GPIO as GPIO
import time
from Adafruit_CharLCD import Adafruit_CharLCD

TRIG = 20
ECHO = 21

# LCD setup
lcd = Adafruit_CharLCD(
    rs=26,
    en=19,
    d4=13,
    d5=6,
    d6=5,
    d7=21,
    cols=16,
    lines=2
)

GPIO.setmode(GPIO.BCM)
GPIO.setup(TRIG, GPIO.OUT)
GPIO.setup(ECHO, GPIO.IN)

lcd.clear()
lcd.message("Ultrasonic Sensor")
time.sleep(2)


def distance():
    GPIO.output(TRIG, True)
    time.sleep(0.00001)
    GPIO.output(TRIG, False)

    start = time.time()
    while GPIO.input(ECHO) == 0:
        start = time.time()

    while GPIO.input(ECHO) == 1:
        stop = time.time()

    elapsed = stop - start
    dist = (elapsed * 34300) / 2
    return dist


try:
    while True:
        dist = distance()

        lcd.clear()
        lcd.message("Distance:\n")
        lcd.message("{:.1f} cm".format(dist))

        print("Distance = {:.1f} cm".format(dist))

        time.sleep(1)

except KeyboardInterrupt:
    lcd.clear()
    GPIO.cleanup()
