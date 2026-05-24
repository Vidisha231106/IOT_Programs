import RPi.GPIO as RAJ
import time as wait

button_pin = 21
led_pin = 20

RAJ.setmode(RAJ.BCM)

# Button as input
RAJ.setup(button_pin, RAJ.IN, pull_up_down=RAJ.PUD_UP)

# LED as output
RAJ.setup(led_pin, RAJ.OUT)

try:
    while True:

        button_var = RAJ.input(button_pin)

        if button_var == False:

            RAJ.output(led_pin, True)

            print("Switch Pressed..")

            wait.sleep(0.2)

        else:

            RAJ.output(led_pin, False)

            print("Switch not pressed...")

            wait.sleep(0.2)

except KeyboardInterrupt:

    print("Keyboard interrupt detected")

    RAJ.cleanup()