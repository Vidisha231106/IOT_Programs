#include <LiquidCrystal.h>

// LCD pin connections
LiquidCrystal lcd(13, 12, 11, 10, 9, 8);

// Pin definitions
int PIR_SENSOR = 5;

int RED_LED = 7;

int BLUE_LED = 6;

void setup()
{
    // Configure PIR sensor as input
    pinMode(PIR_SENSOR, INPUT_PULLUP);

    // Configure LEDs as output
    pinMode(RED_LED, OUTPUT);

    pinMode(BLUE_LED, OUTPUT);

    // Initialize LCD
    lcd.begin(20, 4);

    // Display startup messages
    lcd.setCursor(0, 0);
    lcd.print("MOTION SENSOR");

    lcd.setCursor(0, 1);
    lcd.print("MOTION DETECTION");

    lcd.setCursor(0, 2);
    lcd.print("SYSTEM READY");

    delay(2000);

    lcd.clear();
}

void loop()
{
    // Read PIR sensor value
    int PIR_VALUE = digitalRead(PIR_SENSOR);

    // Motion detected
    if (PIR_VALUE == LOW)
    {
        lcd.clear();

        lcd.setCursor(0, 0);
        lcd.print("MOTION DETECTED");

        // RED LED ON
        digitalWrite(RED_LED, HIGH);

        // BLUE LED OFF
        digitalWrite(BLUE_LED, LOW);

        delay(200);
    }

    // No motion
    else
    {
        lcd.clear();

        lcd.setCursor(0, 0);
        lcd.print("NO MOTION");

        // BLUE LED ON
        digitalWrite(BLUE_LED, HIGH);

        // RED LED OFF
        digitalWrite(RED_LED, LOW);

        delay(200);
    }
}