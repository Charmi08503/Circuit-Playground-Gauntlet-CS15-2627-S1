"""Task Overview:
Your Circuit Playground will represent binary numbers using the NeoPixels and then print the converted value as a base 10 number to the terminal.
    - 0 will be represented by a blank NeoPixel
    - 1 will be represented by a white NeoPixel
    - The Circuit Playground will start blank, waiting for input.
Starting from pixel 0, the circuit playground will do the following:
    - When Button A is pressed, the next NeoPixel will be a 0.
    - When Button B is pressed, the next NeoPixel will be a 1.
    - When all 10 values have been assigned, convert the number to base 10 and print it to the terminal

If you have a binary number stored as a string, such as this:
"1011010010"

You can convert it to a decimal value like this:
value = int("1011010010", 2)
"""

from adafruit_circuitplayground.express import cpx
import time

cpx.pixels.brightness = 0.3

binary_number = ""
count = 0

previous_a = False
previous_b = False

cpx.pixels.fill((0, 0, 0))

while True:
    button_a = cpx.button_a
    button_b = cpx.button_b

    if button_a and not previous_a and count < 10:
        binary_number += "0"
        count += 1

    elif button_b and not previous_b and count < 10:
        binary_number += "1"
        cpx.pixels[count] = (255, 255, 255)
        count += 1

    if count == 10:
        value = int(binary_number, 2)
        print(value)

        time.sleep(1)

        binary_number = ""
        count = 0
        cpx.pixels.fill((0, 0, 0))

    previous_a = button_a
    previous_b = button_b

    time.sleep(0.05)
