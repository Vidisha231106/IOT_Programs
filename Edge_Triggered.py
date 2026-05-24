import RPi.GPIO as RAJ

RAJ.setmode(RAJ.BCM)

# GPIO23 uses pull-down resistor
RAJ.setup(23, RAJ.IN, pull_up_down=RAJ.PUD_DOWN)

# GPIO24 uses pull-up resistor
RAJ.setup(24, RAJ.IN, pull_up_down=RAJ.PUD_UP)

try:
    while True:

        # Check button on GPIO23
        if RAJ.input(23) == 1:
            print("Pressed button 1")

        # Check button on GPIO24
        if RAJ.input(24) == 0:
            print("Pressed button 2")

except KeyboardInterrupt:
    RAJ.cleanup()