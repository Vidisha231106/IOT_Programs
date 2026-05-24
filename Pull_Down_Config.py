import RPi.GPIO as RAJ
import time as wait

button_pin = 21
led_pin = 23

RAJ.setmode(RAJ.BCM)

# Input with pull-down resistor
RAJ.setup(button_pin, RAJ.IN, pull_up_down=RAJ.PUD_DOWN)

# LED output
RAJ.setup(led_pin, RAJ.OUT)

try:
    while True:

        button_var = RAJ.input(button_pin)

        if button_var == True:

            RAJ.output(led_pin, True)

            print("Button pressed...")

            wait.sleep(0.2)

        else:

            RAJ.output(led_pin, False)

            print("Button not pressed...")

            wait.sleep(0.2)

except KeyboardInterrupt:

    print("Keyboard interrupt detected")

    RAJ.cleanup()