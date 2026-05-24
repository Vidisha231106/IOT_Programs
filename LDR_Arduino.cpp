#include <LiquidCrystal.h>

// LCD pin connections
LiquidCrystal lcd(13, 12, 11, 10, 9, 8);

// LDR connected to analog pin A0
int LDR_sensor_Pin = A0;

// Variable to store ADC value
int LDR_sensor_ADC_Value = 0;

// LED pin
int RED_LED = 7;

void setup()
{
    // Initialize LCD
    lcd.begin(20, 4);

    // Configure LED as output
    pinMode(RED_LED, OUTPUT);

    // Startup messages
    lcd.setCursor(0, 0);
    lcd.print("LDR BASED LIGHT");

    lcd.setCursor(0, 1);
    lcd.print("INTENSITY");

    lcd.setCursor(0, 2);
    lcd.print("MONITORING");

    delay(2000);

    lcd.clear();
}

void loop()
{
    // Read analog value from LDR
    LDR_sensor_ADC_Value = analogRead(LDR_sensor_Pin);

    // Display message
    lcd.setCursor(0, 0);
    lcd.print("LDR ADC VALUE:");

    // Display ADC value
    lcd.setCursor(0, 1);
    lcd.print(LDR_sensor_ADC_Value);

    // If light intensity is high
    if (LDR_sensor_ADC_Value >= 100)
    {
        digitalWrite(RED_LED, HIGH);
    }

    // Otherwise
    else
    {
        digitalWrite(RED_LED, LOW);
    }

    delay(200);
}