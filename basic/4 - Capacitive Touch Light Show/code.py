"""Task Overview:
Whenever user touches a capacitive touch pad:
    - The associated NeoPixel turns on or off, switching between its current state.
    - The associated NeoPixels are as follows:
        - A1 - 5, 6
        - A2 - 7, 8
        - A3 - 9
        - A4 - 0
        - A5 - 1, 2
        - A6 - 3
        - A7 - 4
"""

from adafruit_circuitplayground.express import cpx
import time

# Setup code goes here
cpx.pixels.brightness = 0.3

# Track whether each light is on or off
states = [False, False, False, False, False, False, False]

# Track whether each pad was touched previously
previous_touches = [False, False, False, False, False, False, False]

# Store the NeoPixel numbers for each pad
pixels = [
    [5, 6],
    [7, 8],
    [9],
    [0],
    [1, 2],
    [3],
    [4]
]

while True:

    # Read the current touch states
    touches = [
        cpx.touch_A1,
        cpx.touch_A2,
        cpx.touch_A3,
        cpx.touch_A4,
        cpx.touch_A5,
        cpx.touch_A6,
        cpx.touch_A7
    ]

    for i in range(7):

        # Check for a new touch
        if touches[i] and not previous_touches[i]:

            # Toggle the light state
            states[i] = not states[i]

            # Update the associated NeoPixels
            for pixel in pixels[i]:
                if states[i]:
                    cpx.pixels[pixel] = (0, 0, 255)
                else:
                    cpx.pixels[pixel] = (0, 0, 0)

        # Remember the current touch state
        previous_touches[i] = touches[i]

    time.sleep(0.02)
