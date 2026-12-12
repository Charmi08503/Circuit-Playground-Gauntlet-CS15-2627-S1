"""Task Overview:
Whenever user shakes the Circuit Playground Express:
    - A random integer is chosen between 1-6.
    - The Circuit Playground Express lights up that many NeoPixels in a color of your choice.
"""

from adafruit_circuitplayground.express import cpx
import random
import time

# Setup code goes here
cpx.pixels.brightness = 0.3

while True:
    # Check if Circuit Playground is shaken
    if cpx.shake(shake_threshold=20):

        # Choose a random number from 1 to 6
        number = random.randint(1, 6)

        # Turn off all NeoPixels
        cpx.pixels.fill((0, 0, 0))

        # Light up the number of pixels selected
        for i in range(number):
            cpx.pixels[i] = (0, 0, 255)

        time.sleep(0.5)
