import time
import Adafruit_DHT
from Adafruit_CharLCD import Adafruit_CharLCD

# DHT11 setup
sensor = Adafruit_DHT.DHT11
sensor_pin = 17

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

lcd.clear()
lcd.message("DHT11 Sensor")

time.sleep(2)

while True:

    humidity, temperature = Adafruit_DHT.read_retry(sensor, sensor_pin)

    lcd.clear()

    lcd.message("Temp = {:.1f} C\n".format(temperature))
    lcd.message("Hum  = {:.1f}%".format(humidity))

    print("TEMP = {:.1f}°C".format(temperature))
    print("HUM  = {:.1f}%".format(humidity))

    time.sleep(2)