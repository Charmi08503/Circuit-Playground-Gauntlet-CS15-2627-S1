"""Task Overview:
Create a reaction game that can be played with 2 players. One player will be "Red" and the other "Blue". Red will have the Button A and Blue will have Button B. When the NeoPixels all turn white, the player who presses their button first wins. If a player presses early, they lose. The events in the game should carry out as below:
    - At the start of the game, NeoPixels 0-4 will be red and NeoPixels 5-9 should be blue.
    - The game should wait for a random number of seconds and then turn the NeoPixels all white (do not use sleep as it will not catch if someone pressed early)
    - If someone pressed early, they lose and their opponent wins.
    - If nobody pressed early, the person who pressed first after the lights turned white wins.
    - Display the color of the winner on all the NeoPixels
    - Include a sound when showing the winner.
"""

from adafruit_circuitplayground.express import cpx
import time
import random

cpx.pixels.brightness = 0.3

red = (255, 0, 0)
blue = (0, 0, 255)
white = (255, 255, 255)

while True:

    # Wait until both players release their buttons
    while cpx.button_a or cpx.button_b:
        pass

    # Show starting colours
    for i in range(5):
        cpx.pixels[i] = red
    for i in range(5, 10):
        cpx.pixels[i] = blue

    wait_time = random.randint(2, 5)
    start_time = time.monotonic()

    previous_a = False
    previous_b = False
    winner = None

    # Random waiting period
    while time.monotonic() - start_time < wait_time:
        button_a = cpx.button_a
        button_b = cpx.button_b

        if button_a and not previous_a:
            winner = blue
            break

        if button_b and not previous_b:
            winner = red
            break

        previous_a = button_a
        previous_b = button_b

    # If nobody pressed early
    if winner == None:
        cpx.pixels.fill(white)

        previous_a = cpx.button_a
        previous_b = cpx.button_b

        # Wait for the first player to react
        while winner == None:
            button_a = cpx.button_a
            button_b = cpx.button_b

            if button_a and not previous_a:
                winner = red

            elif button_b and not previous_b:
                winner = blue

            previous_a = button_a
            previous_b = button_b

    # Display the winner
    cpx.pixels.fill(winner)
    cpx.play_tone(440, 0.3)

    time.sleep(2)
