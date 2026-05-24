import RPi.GPIO as GPIO
import time

# GPIO pin numbers
LED1 = 21
LED2 = 22

# Use BCM numbering
GPIO.setmode(GPIO.BCM)

# Disable warnings
GPIO.setwarnings(False)

# Set pins as output
GPIO.setup(LED1, GPIO.OUT)
GPIO.setup(LED2, GPIO.OUT)

try:
    while True:

        # Turn ON both LEDs
        GPIO.output(LED1, True)
        GPIO.output(LED2, True)

        print("Both LEDs ON")

        # Wait for 1 second
        time.sleep(1)

        # Turn OFF both LEDs
        GPIO.output(LED1, False)
        GPIO.output(LED2, False)

        print("Both LEDs OFF")

        # Wait for 1 second
        time.sleep(1)

except KeyboardInterrupt:

    print("Program stopped")

    # Reset GPIO settings
    GPIO.cleanup()