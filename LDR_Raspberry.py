#Overcomplicated

import time
import RPi.GPIO as GPIO
from Adafruit_CharLCD import Adafruit_CharLCD

# MCP3008 ADC pins
CLK = 11
MISO = 9
MOSI = 10
CS = 8

# LDR on channel 0 of MCP3008
LDR_CHANNEL = 0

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
GPIO.setup(CLK, GPIO.OUT)
GPIO.setup(MOSI, GPIO.OUT)
GPIO.setup(MISO, GPIO.IN)
GPIO.setup(CS, GPIO.OUT)


def read_adc(channel):
    GPIO.output(CS, True)
    GPIO.output(CLK, False)
    GPIO.output(CS, False)

    for i in range(11):
        if channel & (1 << (9 - i)):
            GPIO.output(MOSI, True)
        else:
            GPIO.output(MOSI, False)

        GPIO.output(CLK, True)
        GPIO.output(CLK, False)

    adc_out = 0
    for i in range(12):
        GPIO.output(CLK, True)
        GPIO.output(CLK, False)
        adc_out = (adc_out << 1) | GPIO.input(MISO)

    GPIO.output(CS, True)
    return adc_out >> 1


lcd.clear()
lcd.message("LDR Monitoring")
time.sleep(2)

try:
    while True:
        adc_value = read_adc(LDR_CHANNEL)
        intensity = (adc_value / 1023) * 100

        lcd.clear()
        lcd.message("Light: {:.0f}%\n".format(intensity))
        lcd.message("ADC: {}".format(adc_value))

        print("ADC Value: {} | Intensity: {:.1f}%".format(adc_value, intensity))

        time.sleep(1)

except KeyboardInterrupt:
    lcd.clear()
    GPIO.cleanup()
