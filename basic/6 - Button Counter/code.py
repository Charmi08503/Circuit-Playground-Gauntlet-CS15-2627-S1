"""Task Overview:
Whenever the user presses Button A:
    - Increase the count by 1
Whenever the user presses Button B:
    - Decrease the count by 1
While the count is positive, the count should be represented with:
    - A yellow neopixel lit up in the ones place value
    - A red neopixel lit up in the tens place value
    - A blue neopixel lit up in the hundreds place value
    - If there is overlap, the color should appear as expected when those colors are mixed (ie: red and yellow make orange, blue and red make purple, blue and yellow make green, all 3 should make white in this case)
Do not allow the count to be negative
"""

from adafruit_circuitplayground.express import cpx
import time

# Setup code goes here
cpx.pixels.brightness = 0.3

count = 0

previous_a = False
previous_b = False

while True:

    # Check button states
    button_a = cpx.button_a
    button_b = cpx.button_b

    # Increase count when Button A is pressed
    if button_a and not previous_a:
        count += 1

    # Decrease count when Button B is pressed
    if button_b and not previous_b:
        if count > 0:
            count -= 1

    # Separate the place values
    ones = count % 10
    tens = (count // 10) % 10
    hundreds = count // 100

    # Update each NeoPixel
    for i in range(10):

        yellow = i < ones
        red = i < tens
        blue = i < hundreds

        if yellow and red and blue:
            cpx.pixels[i] = (255, 255, 255)

        elif yellow and red:
            cpx.pixels[i] = (255, 128, 0)

        elif red and blue:
            cpx.pixels[i] = (128, 0, 255)

        elif yellow and blue:
            cpx.pixels[i] = (0, 255, 0)

        elif yellow:
            cpx.pixels[i] = (255, 255, 0)

        elif red:
            cpx.pixels[i] = (255, 0, 0)

        elif blue:
            cpx.pixels[i] = (0, 0, 255)

        else:
            cpx.pixels[i] = (0, 0, 0)

    # Remember previous button states
    previous_a = button_a
    previous_b = button_b

    time.sleep(0.05)
