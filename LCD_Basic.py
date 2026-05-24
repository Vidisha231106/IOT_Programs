from Adafruit_CharLCD import Adafruit_CharLCD
import time as wait

# LCD pin configuration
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

# Clear LCD
lcd.clear()

# Display message
lcd.message("Welcome")

wait.sleep(3)

lcd.clear()

# Display another message
lcd.message("Hello Raspberry Pi")

wait.sleep(5)

lcd.clear()