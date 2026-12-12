"""Task Overview:
Program a spinning rainbow on the NeoPixels. Each NeoPixel should start as a different color. Then the colors should move over by one position every 0.25 seconds.
    - When the switch is True the colors should shift clockwise
    - When the switch is False, the colors should shift counterclockwise
"""

from adafruit_circuitplayground.express import cpx
import time

cpx.pixels.brightness = 0.3

colors = [
    (255, 0, 0),
    (255, 127, 0),
    (255, 255, 0),
    (0, 255, 0),
    (0, 0, 255),
    (75, 0, 130),
    (148, 0, 211),
    (255, 0, 255),
    (255, 255, 255),
    (0, 255, 255)
]

while True:
    for i in range(10):
        cpx.pixels[i] = colors[i]

    if cpx.switch:
        colors.insert(0, colors.pop())
    else:
        colors.append(colors.pop(0))

    time.sleep(0.25)
