import RPi.GPIO as GPIO
import time
import picamera

GPIO.setwarnings(False)

GPIO.setmode(GPIO.BCM)

# LED output
GPIO.setup(3, GPIO.OUT)

# PIR sensor input
GPIO.setup(21, GPIO.IN)

camera = picamera.PiCamera()

camera.resolution = (1024, 768)

try:

    while True:

        val = GPIO.input(21)

        if val == 1:

            print("Object Detected")

            GPIO.output(3, True)

            camera.start_preview()

            camera.start_recording('/home/pi/video.h264')

            time.sleep(10)

            camera.stop_recording()

            camera.stop_preview()

            time.sleep(1)

        else:

            print("No Object")

            GPIO.output(3, False)

            time.sleep(1)

except KeyboardInterrupt:

    print("Stop Process")

    GPIO.cleanup()