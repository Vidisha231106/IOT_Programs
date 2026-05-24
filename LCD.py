import RPi.GPIO as GPIO
import time

# LCD pin configuration
LCD_RS = 26
LCD_E  = 19
LCD_D4 = 13
LCD_D5 = 6
LCD_D6 = 5
LCD_D7 = 21

# LCD constants
LCD_WIDTH = 16

LCD_CHR = True
LCD_CMD = False

LCD_LINE_1 = 0x80
LCD_LINE_2 = 0xC0

E_PULSE = 0.0005
E_DELAY = 0.0005


# -----------------------------------
# MAIN PROGRAM
# -----------------------------------

def main():

    GPIO.setwarnings(False)
    GPIO.setmode(GPIO.BCM)

    # Setup GPIO pins
    GPIO.setup(LCD_E, GPIO.OUT)
    GPIO.setup(LCD_RS, GPIO.OUT)

    GPIO.setup(LCD_D4, GPIO.OUT)
    GPIO.setup(LCD_D5, GPIO.OUT)
    GPIO.setup(LCD_D6, GPIO.OUT)
    GPIO.setup(LCD_D7, GPIO.OUT)

    # Initialize LCD
    lcd_init()

    while True:

        lcd_string("Raspberry Pi", LCD_LINE_1)
        lcd_string("LCD Interface", LCD_LINE_2)

        time.sleep(3)

        lcd_string("Hello Vidisha", LCD_LINE_1)
        lcd_string("IoT with RPi", LCD_LINE_2)

        time.sleep(3)


# -----------------------------------
# INITIALIZE LCD
# -----------------------------------

def lcd_init():

    lcd_byte(0x33, LCD_CMD)
    lcd_byte(0x32, LCD_CMD)

    lcd_byte(0x28, LCD_CMD)  # 4-bit mode
    lcd_byte(0x0C, LCD_CMD)  # Display ON
    lcd_byte(0x06, LCD_CMD)  # Cursor move
    lcd_byte(0x01, LCD_CMD)  # Clear display

    time.sleep(E_DELAY)


# -----------------------------------
# SEND BYTE TO LCD
# -----------------------------------

def lcd_byte(bits, mode):

    GPIO.output(LCD_RS, mode)

    # Clear data pins
    GPIO.output(LCD_D4, False)
    GPIO.output(LCD_D5, False)
    GPIO.output(LCD_D6, False)
    GPIO.output(LCD_D7, False)

    # High bits
    if bits & 0x10 == 0x10:
        GPIO.output(LCD_D4, True)

    if bits & 0x20 == 0x20:
        GPIO.output(LCD_D5, True)

    if bits & 0x40 == 0x40:
        GPIO.output(LCD_D6, True)

    if bits & 0x80 == 0x80:
        GPIO.output(LCD_D7, True)

    lcd_toggle_enable()

    # Clear data pins again
    GPIO.output(LCD_D4, False)
    GPIO.output(LCD_D5, False)
    GPIO.output(LCD_D6, False)
    GPIO.output(LCD_D7, False)

    # Low bits
    if bits & 0x01 == 0x01:
        GPIO.output(LCD_D4, True)

    if bits & 0x02 == 0x02:
        GPIO.output(LCD_D5, True)

    if bits & 0x04 == 0x04:
        GPIO.output(LCD_D6, True)

    if bits & 0x08 == 0x08:
        GPIO.output(LCD_D7, True)

    lcd_toggle_enable()


# -----------------------------------
# ENABLE TOGGLE
# -----------------------------------

def lcd_toggle_enable():

    time.sleep(E_DELAY)

    GPIO.output(LCD_E, True)

    time.sleep(E_PULSE)

    GPIO.output(LCD_E, False)

    time.sleep(E_DELAY)


# -----------------------------------
# DISPLAY STRING
# -----------------------------------

def lcd_string(message, line):

    message = message.ljust(LCD_WIDTH, " ")

    lcd_byte(line, LCD_CMD)

    for i in range(LCD_WIDTH):

        lcd_byte(ord(message[i]), LCD_CHR)


# -----------------------------------
# RUN PROGRAM
# -----------------------------------

if __name__ == '__main__':

    try:
        main()

    except KeyboardInterrupt:

        pass

    finally:

        lcd_byte(0x01, LCD_CMD)
        GPIO.cleanup()