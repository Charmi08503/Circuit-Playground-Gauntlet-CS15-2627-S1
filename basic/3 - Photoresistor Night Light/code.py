"""Task Overview:
Whenever the light detected by the Circuit Playground Express drops below a certain threshold:
    - The NeoPixels light up.

Whenever the light detected rises above a certain threshold:
    - The NeoPixels turn off.
You may choose the threshold value so that the program works in an expected way.
"""

from adafruit_circuitplayground.express import cpx
import time

# Setup code goes here
cpx.pixels.brightness = 0.3

threshold = 50

while True:
    # Read the light level
    light = cpx.light

    # Turn on NeoPixels when it is dark
    if light < threshold:
        cpx.pixels.fill((255, 255, 255))

    # Turn off NeoPixels when it is bright
    else:
        cpx.pixels.fill((0, 0, 0))

    time.sleep(0.1)
