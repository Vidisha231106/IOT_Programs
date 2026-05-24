# Raspberry Pi and Arduino - Questions & Answers

---

## Q1: Write short notes on Raspberry Pi installation, commands and pin configuration

### Raspberry Pi Installation

The Raspberry Pi is a low-cost mini-computer that requires an operating system to function, typically installed on an SD card with at least 8 GB of storage. There are two primary methods for installation:

**NOOBS (New Out Of Box Software):** The SD card is formatted using a specialized tool, and the extracted NOOBS archive files are copied directly onto it. Once the card is inserted into the Pi and powered up, the user can select and install the Raspbian operating system from an on-screen menu.

**Raspbian Image:** This method involves downloading the Raspbian image file and using a tool like Win32 Disk Imager to "burn" or write the image directly to the formatted SD card. After installation, the Pi can be accessed via a connected monitor, keyboard, and mouse, or remotely using tools like Putty or a Remote Desktop Server.
### Essential Commands

Operating the Raspberry Pi involves using both Linux terminal commands for system management and Python commands for hardware interaction.

**System/Terminal Commands:**
- `sudo apt-get update` and `sudo apt-get upgrade`: Update the package list and install the latest software versions
- `ifconfig`: Displays network information, including the current IP address
- `sudo reboot`: Restarts the system
- `sudo halt`: Shuts down the system
- `nano [filename]`: Opens a built-in text editor to create or modify files

**Python GPIO Commands:**
- `import RPi.GPIO as GPIO`: Imports the necessary library to control the physical pins
- `GPIO.setmode()`: Configures whether to use the BCM or BOARD numbering system
- `GPIO.setup(pin, GPIO.OUT/IN)`: Defines whether a specific pin will act as an input or an output
- `GPIO.output(pin, True/False)`: Sets an output pin to HIGH (on) or LOW (off)
- `GPIO.cleanup()`: Resets the GPIO pins to a neutral state when a program ends

### Pin Configuration

The Raspberry Pi (such as the Model 3 B+) features a 40-pin header that allows it to interface with external hardware like sensors and actuators. There are two ways to reference these pins in programming:

**BOARD Mode:** Refers to the physical location of the pins on the header, numbered 1 through 40

**BCM Mode:** Refers to the Broadcom SOC channel numbers (e.g., GPIO21), which do not follow the physical order of the pins

The header includes various types of pins:
- **Power Pins:** Provide 3.3V and 5V to connected devices
- **Ground Pins (GND):** Provide the common return path for the electrical circuit
- **General Purpose I/O (GPIO):** Standard pins that can be programmed as inputs or outputs
- **Specialized Communication Pins:** Include pins dedicated to protocols such as I2C (SDA/SCL), SPI (MOSI/MISO/SCLK), and UART (TXD/RXD)

---

## Q2: List the applications of Raspberry Pi with its unique features

### Unique Features of Raspberry Pi

- **Low-Cost Computing:** Provides a full-fledged computing environment similar to a desktop PC at very low cost
- **Versatile Programming:** Supports multiple programming languages, most notably Python and Scratch
- **Connectivity:** Modern models include onboard Wi-Fi, Bluetooth, and Ethernet capabilities for seamless networking
- **Hardware Interfacing:** Features GPIO header that allows direct interaction with external sensors, actuators, and electronic components
- **Compact Form Factor:** Versions like the Raspberry Pi Zero offer highly reduced size for space-limited projects
- **Low Power Requirements:** Can be powered using a standard 5V micro-USB connection, such as a mobile phone charger
- **Processing Power:** High-end models like the Pi 3 Model B+ feature a 1.4 GHz 64-bit quad-core processor and up to 1 GB of RAM

### Applications of Raspberry Pi

**Smart IoT Systems:**
- Home Automation: Controlling lights and appliances remotely through single-node systems
- Environmental Monitoring: Systems for air quality monitoring (smoke, dust, gas detection) and weather monitoring (temperature, humidity, wind speed)
- Precision Agriculture: Used in smart farming applications requiring big data analysis in the cloud

**Security and Surveillance:**
- Face Recognition: Implementing advanced detection methods like Haar cascades or CNNs using the Pi Camera and OpenCV
- Smart Motion Detection: Capturing images upon detecting motion and automatically uploading them to a Gmail account

**Disaster Management:**
- Landslide Detection: Utilizing pressure, tilt, and rain sensors to predict natural disasters in hilly areas
- Forest Fire Detection: Deploying multiple nodes to monitor CO₂ levels, humidity, and temperature in remote forests

**Robotics and Automation:**
- Line-Following Robots: Acting as the central controller for robots that follow visual paths using IR sensors and motor drivers
- Industrial Process Control: Managing measurement and automation in industrial settings

**General Computing and Entertainment:**
- Web Servers: Serving as a host for web-based applications
- Retro Gaming: Creating gaming consoles for retro-style play
- Remote Appliance Control: Integrating with mobile applications like Blynk and Cayenne

---

## Q3: Write a Python code for Controlling LED with Raspberry Pi with a neat diagram

### Circuit Diagram and Connections

The circuit involves connecting LEDs to the Raspberry Pi's GPIO pins using two LEDs and two 330-ohm resistors:
- **LED 1:** Connect the anode (longer leg) to GPIO21 and the cathode (shorter leg) to ground (GND)
- **LED 2:** Connect the anode to GPIO20 and the cathode to GND
- **Resistors:** Place a 330-ohm resistor in series with each LED to limit current and prevent damage

### Python Code for LED Blinking

```python
import RPi.GPIO as RAJ
import time as wait

# Define the BCM pin numbers for the LEDs
ledPin1 = 21 
ledPin2 = 20 

def setup():
    RAJ.setmode(RAJ.BCM)           # Use Broadcom (BCM) pin numbering
    RAJ.setwarnings(False)         # Disable GPIO warnings
    RAJ.setup(ledPin1, RAJ.OUT)    # Configure GPIO21 as an output
    RAJ.setup(ledPin2, RAJ.OUT)    # Configure GPIO20 as an output

def loop():
    while True:
        print("BOTH LED on")
        RAJ.output(ledPin1, RAJ.HIGH)  # Turn LED 1 ON
        RAJ.output(ledPin2, RAJ.HIGH)  # Turn LED 2 ON
        wait.sleep(1.0)                # Wait for 1 second
        
        print("BOTH LED off")
        RAJ.output(ledPin1, RAJ.LOW)   # Turn LED 1 OFF
        RAJ.output(ledPin2, RAJ.LOW)   # Turn LED 2 OFF
        wait.sleep(1.0)                # Wait for 1 second

def endprogram():
    RAJ.output(ledPin1, RAJ.LOW)   # Ensure LEDs are off on exit
    RAJ.output(ledPin2, RAJ.LOW)
    RAJ.cleanup()                   # Reset GPIO settings

if __name__ == '__main__':
    setup()
    try:
        loop()
    except KeyboardInterrupt:
        endprogram()
```

### Key Python Commands Used

- `RAJ.setmode(RAJ.BCM)`: Configures the Pi to refer to pins by their Broadcom SOC channel numbers
- `RAJ.setup(pin, RAJ.OUT)`: Sets the specified pin to function as an output
- `RAJ.output(pin, True/False)`: Sends a HIGH (3.3V) or LOW (0V) signal to the pin
- `RAJ.cleanup()`: Cleans up the GPIO resources when the program finishes


---

## Q4: With a python code show how LED works with Pi device

### Circuit Diagram and Connections

The circuit requires two LEDs, two 330-ohm resistors, and jumper wires. The resistors are essential to limit current and protect the LEDs from damage.

**Setup:**
- **LED 1 (Red):** Connect the anode to GPIO21 and the cathode to ground (GND)
- **LED 2 (Green):** Connect the anode to GPIO20 and the cathode to GND
- **Resistors:** Each LED is placed in series with a 330-ohm resistor

### Python Code for LED Blinking

```python
import RPi.GPIO as RAJ
import time as wait

# Define the GPIO pins for the LEDs
LED_PIN1 = 20 
LED_PIN2 = 21 

# Configure the Pi
RAJ.setmode(RAJ.BCM)               # Refer to pins by Broadcom (BCM) numbers
RAJ.setwarnings(False)             # Disable warning messages
RAJ.setup(LED_PIN1, RAJ.OUT)       # Set GPIO20 as an output pin
RAJ.setup(LED_PIN2, RAJ.OUT)       # Set GPIO21 as an output pin

try:
    while True:
        print("Two LED ON")
        RAJ.output(LED_PIN1, True)     # Turn LED 1 ON (3.3V)
        RAJ.output(LED_PIN2, True)     # Turn LED 2 ON (3.3V)
        wait.sleep(1)                  # Wait for 1 second
        
        print("Two LED OFF")
        RAJ.output(LED_PIN1, False)    # Turn LED 1 OFF (0V)
        RAJ.output(LED_PIN2, False)    # Turn LED 2 OFF (0V)
        wait.sleep(1)                  # Wait for 1 second

except KeyboardInterrupt:
    RAJ.cleanup()                  # Reset all GPIO pins to neutral state
```

### Explanation of Key Commands

- `import RPi.GPIO as RAJ`: Accesses the GPIO control library
- `RAJ.setmode(RAJ.BCM)`: Configures the program to use Broadcom SOC channel numbers
- `RAJ.setup(pin, RAJ.OUT)`: Prepares a specific pin to send a signal out to a device like an LED
- `RAJ.output(pin, True/False)`: Sends a HIGH (3.3V) or LOW (0V) voltage to the pin
- `RAJ.cleanup()`: Essential for resetting the GPIO settings when the program ends


---

## Q5: In detail explain the Installation of I2C driver on Raspberry Pi and SPI (serial peripheral interface) with Raspberry Pi

### Installation of I2C Driver on Raspberry Pi

The I2C driver is pre-installed in newer Raspbian distributions but is disabled by default. Follow these steps to enable and configure it:

1. **Connect to the Internet:** Ensure your Raspberry Pi has an active internet connection

2. **Enable the Driver:** Open the blacklist configuration file:
   ```
   sudo nano /etc/modprobe.d/raspi-blacklist.conf
   ```
   Add a `#` at the beginning of the line `blacklist i2c-bcm2708` to comment it out, then save and exit.

3. **Edit Modules File:** Open the modules file:
   ```
   sudo nano /etc/modules
   ```
   Add `i2c-dev` on a new line at the end of the file, then save and exit.

4. **Install I2C Tools:**
   ```
   sudo apt-get install i2c-tools
   ```
   (If you encounter a "404 error," update your package list first using `sudo apt-get update`)

5. **Configure User Permissions:** Add the "pi" user to the I2C group:
   ```
   sudo adduser pi i2c
   ```

6. **Reboot:** Restart the system:
   ```
   sudo shutdown -r now
   ```

7. **Test the Connection:** After rebooting, verify if a connected device is detected. For Revision 2 boards:
   ```
   sudo i2cdetect -y 1
   ```

8. **Install Python Module:** Install the necessary module:
   ```
   sudo apt-get install python-smbus
   ```

**Alternative GUI Method:** You can also enable I2C via `Menu > Preferences > Raspberry Pi Configuration > Interfaces` tab and set I2C to Enabled.

### Serial Peripheral Interface (SPI) with Raspberry Pi

Similar to I2C, SPI must be manually enabled in the Raspbian operating system.

1. **Enable SPI in Blacklist:** Open the blacklist file:
   ```
   sudo nano /etc/modprobe.d/raspi-blacklist.conf
   ```
   Locate the line `blacklist spi-bcm2408` and add a `#` at the start to become `#blacklist spi-bcm2408`.

2. **Install the Python SPI Library:** The Pi uses a Python library called py-spidev to communicate via SPI. Install it using:
   ```
   cd ~
   sudo apt-get install python-dev
   git clone git://github.com/doceme/py-spidev
   cd py-spidev/
   sudo python setup.py install
   ```

3. **Reboot:** Restart your Raspberry Pi to finalize the changes:
   ```
   sudo shutdown -r now
   ```

Once these steps are completed, the Raspberry Pi is ready to interface with SPI-compatible hardware.


---

## Q6: Write the steps for reading an edge triggered input using Pi device

Reading an edge-triggered input on a Raspberry Pi involves detecting the exact moment a signal changes from one state to another. A rising-edge occurs when the signal changes from low to high, while a falling-edge occurs when it changes from high to low.

### 1. Hardware Connection

Choose a configuration to define the default state of the input pin:

**Pull-Up Configuration (detects a Rising Edge):**
- Connect one terminal of your switch to +5V and the other to a GPIO pin (e.g., GPIO21)
- Connect a 10K resistor between the GPIO pin and ground to keep it "LOW" by default

**Pull-Down Configuration (detects a Falling Edge):**
- Connect one terminal of the switch to ground and the other to the GPIO pin
- Connect a 10K resistor between the GPIO pin and +5V to keep it "HIGH" by default

### 2. Software Setup in Python

**Import the GPIO Library:**
```python
import RPi.GPIO as RAJ
```

**Configure Pin Numbering and Setup:**
```python
RAJ.setmode(RAJ.BCM)

# For Falling Edge (active low)
RAJ.setup(pin, RAJ.IN, pull_up_down=RAJ.PUD_UP)

# For Rising Edge (active high)
# RAJ.setup(pin, RAJ.IN, pull_up_down=RAJ.PUD_DOWN)
```

### 3. Detecting the Edge Trigger

- **Initiate a Loop:** Create a `while True:` loop to constantly monitor the pin status
- **Read the Pin State:** Use `button_var = RAJ.input(pin)` to capture the current state
- **Execute Action on Detection:** Use an `if` statement to trigger an action when the specific edge is detected
- **Example:** In a pull-up (falling edge) setup, the action triggers if `button_var == False`
- **Add a Short Delay:** Include `time.sleep(0.2)` to manage detection speed and prevent multiple triggers

### 4. Program Termination and Cleanup

- **Handle Interrupts:** Wrap your code in a `try...except KeyboardInterrupt:` block
- **Reset Pins:** Call `RAJ.cleanup()` to ensure all pins are set back to a neutral state for future use


---

## Q7: Illustrate the process of installation of Arduino IDE on Raspberry Pi

### Prerequisites

Before starting the installation, ensure you have the following:
- An active internet connection
- A connected screen, keyboard, and mouse
- A Raspberry Pi running an operating system like Raspbian Jessie (or newer) with a graphical user interface

### Installation Steps

1. **Update the System:** Open the Linux terminal and run:
   ```
   sudo apt-get update && sudo apt-get upgrade
   ```

2. **Install the IDE:** Execute the following command:
   ```
   sudo apt-get install arduino
   ```

3. **Launch the Software:** Once installed, navigate to `Menu > Electronics > Arduino IDE`. A blank programming window will open.

### Configuring the Arduino Board

After launching the IDE, you must configure it to communicate with your specific Arduino hardware:

1. **Hardware Connection:** Connect your Arduino board to one of the Raspberry Pi's USB ports using the appropriate cable

2. **Select the Board:** In the IDE menu, go to `Tools > Board` and select your model (e.g., Arduino Uno)

3. **Select the Port:** Go to `Tools > Serial Port` and choose the correct port address. On a Raspberry Pi, this is typically `/dev/ttyUSB0` or `/dev/ttyACM0`

Once these steps are completed, the Raspberry Pi can be used to write, compile, and upload sketches to the Arduino.


---

## Q8: Explain the interfacing of LDR with Arduino with a neat diagram

### Working Principle

An LDR (Light-Dependent Resistor) uses cadmium sulphide (CdS) photoconductive cells. Its resistance is inversely proportional to light intensity:
- As light increases, the resistance of the cell **decreases**
- As light decreases, the resistance of the cell **increases**

This characteristic makes it ideal for applications like automatic light control, smoke detection, and burglar alarms.

### Hardware Connections

To interface an LDR with an Arduino Uno:

- **LDR Vcc:** Connect to the Arduino +5V pin
- **LDR Ground:** Connect to the Arduino GND pin
- **LDR OUT:** Connect to the Arduino analog pin A0

**Additional components (if included):**
- **LED:** Anode connected to digital pin 7, cathode to ground
- **LCD (16x2 or 20x4):** Connected to digital pins 13, 12, 11, 10, 9, and 8 for data and control signals

### Arduino Sketch Logic

The following logic is used in the Arduino code to read and react to light levels:

1. **Initialization:** Define the analog input pin (A0) and output pins for the LED and LCD
2. **Reading Data:** Use the `analogRead(LDR_sensor_Pin)` command to capture the voltage level from the sensor
3. **Display:** The intensity level is printed on the LCD screen for monitoring
4. **Action:** A conditional statement determines if the environment is dark or bright

```cpp
void loop() { 
  LDR_sensor_ADC_Value = analogRead(LDR_sensor_Pin); // Read from sensor
  lcd.print(LDR_sensor_ADC_Value);                   // Print on LCD
  
  if(LDR_sensor_ADC_Value >= 100) { 
    digitalWrite(RED_LED, HIGH);  // Turn LED ON if threshold met
  } else { 
    digitalWrite(RED_LED, LOW);   // Otherwise turn it OFF
  } 
}
```



---

## Q9: Write a single Python code for the following: Controlling a LED with button, reading digital input as PULL DOWN and PULL UP with explanation, and printing button status

### Limitation of the Raspberry Pi Board

The primary limitation of the Raspberry Pi board is the **absence of onboard analog ports**. This makes it unable to read analog sensors directly without an external analog-to-digital converter (ADC) or an interfaced Arduino.

### Schematic Diagram Description

- **LED Connection:** Connect the LED anode to GPIO20 through a 330-ohm resistor and the cathode to a Ground (GND) pin
- **Pull-Down Configuration (detects HIGH):** Connect a button between +5V and GPIO21. Connect a 10K resistor between GPIO21 and GND
- **Pull-Up Configuration (detects LOW):** Connect a button between GND and GPIO21. Connect a 10K resistor between GPIO21 and +5V

### Combined Python Code

```python
import RPi.GPIO as RAJ
import time as wait

# Pin definitions
LED_PIN = 20
BUTTON_PIN = 21

RAJ.setmode(RAJ.BCM)
RAJ.setwarnings(False)

# To test PULL DOWN (button connected to 5V), use:
RAJ.setup(BUTTON_PIN, RAJ.IN, pull_up_down=RAJ.PUD_DOWN)
# To test PULL UP (button connected to GND), use:
# RAJ.setup(BUTTON_PIN, RAJ.IN, pull_up_down=RAJ.PUD_UP)

RAJ.setup(LED_PIN, RAJ.OUT)

print("Monitoring Button... Press Ctrl+C to stop.")

try:
    while True:
        button_state = RAJ.input(BUTTON_PIN)
        
        # Logic for Pull-Down: True (1) means pressed
        # Logic for Pull-Up: False (0) means pressed
        if button_state == True: 
            print("Button Pressed")
            RAJ.output(LED_PIN, True)   # Turn LED ON
        else:
            print("Button Released")
            RAJ.output(LED_PIN, False)  # Turn LED OFF
            
        wait.sleep(0.2)                 # Debounce delay

except KeyboardInterrupt:
    RAJ.cleanup()                       # Reset GPIO settings
```


---

## Q10: Write a note on I2C protocol and library in detail and its installation in Raspberry Pi model with applications

### I2C Protocol and Applications

The Inter-Integrated Circuit (I2C) protocol allows the Raspberry Pi to communicate with multiple devices (like LCDs and sensors) using only two wires:
- **SDA (Data line):** Carries data signals
- **SCL (Clock line):** Carries clock signals

In IoT, it is commonly used for liquid crystal displays and precision sensors like the BMP180 pressure sensor.

### Installation Steps

1. **Enable the Driver:** Edit the blacklist file:
   ```
   sudo nano /etc/modprobe.d/raspi-blacklist.conf
   ```
   Add a `#` before the line `blacklist i2c-bcm2708`

2. **Add Modules:** Open /etc/modules and add `i2c-dev` on a new line:
   ```
   sudo nano /etc/modules
   ```

3. **Install Tools:**
   ```
   sudo apt-get install i2c-tools
   ```

4. **User Permissions:** Add the user to the I2C group:
   ```
   sudo adduser pi i2c
   ```

5. **Reboot:** Restart the Pi:
   ```
   sudo shutdown -r now
   ```

6. **Library:** Install the smbus module:
   ```
   sudo apt-get install python-smbus
   ```

**Alternative GUI Method:** `Menu > Preferences > Raspberry Pi Configuration > Interfaces`

---

## Q11: Write Python code for the I2C circuit as LCD module for displaying Hello world, blinking text, and Date & Time

### I2C LCD Python Code

```python
import smbus
import time as wait

# I2C Address (typically 0x24 or 0x27)
I2C_ADDR = 0x24 
bus = smbus.SMBus(1)

def main():
    RAJ_lcd_init()  # Initialize the LCD
    
    while True:
        # i. Display Hello World
        RAJ_lcd_string("Hello World", 0x80)  # Line 1
        wait.sleep(2)

        # ii. Display Blinking Text
        for _ in range(3):
            RAJ_lcd_string("Blinking Text", 0xC0)  # Line 2
            wait.sleep(0.5)
            RAJ_lcd_string(" ", 0xC0)              # Clear Line 2
            wait.sleep(0.5)
        
        # iii. Display Date & Time
        current_time = wait.strftime("%d %b %Y %H:%M") 
        RAJ_lcd_string(current_time, 0x80)         # Display on Line 1
        wait.sleep(5)
        RAJ_lcd_byte(0x01, 0)                      # Clear display

if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        pass
```

---

## Q12: Write detailed steps to install Arduino IDE on Raspberry Pi with commands

### Installation Steps

1. **Prepare the System:** Connect the Pi to the internet and ensure you have a screen, keyboard, and mouse attached

2. **Update Package List:** Open the terminal and run:
   ```
   sudo apt-get update
   ```

3. **Upgrade Packages:**
   ```
   sudo apt-get upgrade
   ```

4. **Install the IDE:** Execute the following command:
   ```
   sudo apt-get install arduino
   ```

5. **Launch:** Once complete, the IDE is found under `Menu > Electronics > Arduino IDE`

6. **Configuration:** Connect your Arduino board via USB and select the board model and port (typically `/dev/ttyUSB0` or `/dev/ttyACM0`) from the Tools menu

---

# Quiz Section


## Quiz Question 1.1: Interpret the command: `import RPi.GPIO as GPIO`

This command imports the library necessary to access and control the GPIO (General Purpose Input/Output) pins of the Raspberry Pi. The `as GPIO` part assigns the alias "GPIO" to the library, allowing the programmer to reference its functions using that shorthand (e.g., `GPIO.setup()`) throughout the script.

---

## Quiz Question 1.2: List the 2 modes of Pins in Raspberry Pi

The two modes of pins in Raspberry Pi are:

1. **BOARD Mode:** Refers to the physical pin numbers as ordered on the board's header (1 through 40)
2. **BCM Mode:** Stands for Broadcom SOC channel; refers to GPIO numbers (e.g., GPIO21, GPIO22) which don't follow physical board order

---

## Quiz Question 1.3: List any 2 differences between Raspberry Pi3 and Pi4 models

Differences between Pi 3 Model B and Pi 3 Model B+ include:

1. **Processor Speed:** Pi 3 Model B has a 1.2 GHz processor, while Pi 3 Model B+ is upgraded to 1.4 GHz
2. **Connectivity:** The B+ model introduced dual-band 2.4/5 GHz Wi-Fi and faster Ethernet (300 Mbit/s via USB 2.0)

---

## Quiz Question 1.4: List all the alternate functions available for Raspberry Pi pin configuration

Beyond standard digital I/O, Raspberry Pi pins support:

1. **I2C (Inter-Integrated Circuit):** SDA and SCL pins for communicating with LCDs and pressure sensors
2. **SPI (Serial Peripheral Interface):** MOSI, MISO, SCLK, and CE pins for high-speed serial communication
3. **UART (Universal Asynchronous Receiver-Transmitter):** TXD and RXD pins for serial data transmission and reception
4. **PWM (Pulse Width Modulation):** Used for controlling LED brightness or motor speed
5. **PCM:** Specific pins dedicated to PCM_CLK for audio or clock signals

---

## Quiz Question 1.5: In Pi board the Voltage pins draw _____ voltage with _____ and at least _____ current

**Answer:** In Pi board, the voltage pins draw **5V voltage** with **3.3V** and at least **400mA** current.

---

## Quiz Question 1.6: Mention any 2 IoT based Cloud Platforms

**Answer:** Two popular IoT-based Cloud Platforms are **ThingSpeak** and **SensorCloud**

---

## Quiz Question 1.7: Arduino Uno has got _____ voltage pins & _____ ground pins

**Answer:** Arduino Uno has **3 voltage pins** (Vin, 3.3V, and 5V) and **3 ground pins**

---

## Quiz Question 1.8: Differentiate between `lcd.begin` and `lcd.print`

- **`lcd.begin`:** Used to initialize the LCD module by defining its dimensions (e.g., 16 columns and 2 rows)
- **`lcd.print`:** Used to actually display text strings or variable values on the screen

---

## Quiz Question 1.9: Mention any 2 languages in which Raspberry Pi can be programmed

1. **Python:** The most popular for general-purpose programming and hardware interaction
2. **Scratch:** Visual block-based programming language ideal for beginners

---

## Quiz Question 1.10: Mention any 2 applications of LDR sensors

1. **Automatic Light Control:** Automatically turning lights on/off based on ambient light levels
2. **Burglar Alarm Systems:** Detecting unauthorized entry by monitoring light level changes

---

## Quiz Question 1.11: Name any 2 sensors used for smart home application

1. **PIR Sensors** (Passive Infrared): Used for controlling lights and appliances based on motion detection
2. **DHT11 Sensors:** Used for monitoring temperature and humidity within the home

---

## Additional Quiz Questions

### 1.12: The _____ phase is where collected data over the network are aggregated by the device itself

**Answer:** **Aggregate phase**

---

### 1.13: Differentiate between Gateway & Cloud Gateway

- **Gateway:** Used for data filtering, preprocessing, and communicating to the cloud and vice-versa
- **Cloud Gateway:** Specifically used to transmit data between gateways and the central IoT servers

---

### 1.14: Differentiate between Z-Wave and ZigBee

- **Z-Wave:** Low-powered, low-latency, near-range communication protocol with better reliability than Wi-Fi
- **ZigBee:** Personal area network protocol based on IEEE 802.15.4 standard using mesh networking

---

### 1.15: Mention any 2 differences between IoT & M2M

1. **Communication Flow:** M2M is typically one-way, while IoT flows freely in both directions
2. **Scope:** M2M has limited scope, while IoT is broader with varied connectivity options

---

### 1.16: Ultrasonic sensors use _____ waves to measure the _____ of an object

**Answer:** Ultrasonic sensors use **sound waves** to measure the **distance** of an object

---

## End of Q&A Document