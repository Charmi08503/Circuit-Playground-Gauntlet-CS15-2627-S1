"""Task Overview:
Whenever user presses either the A or B buttons:
    - A tune for a nursery rhyme of your choice plays note by note using play_tone()
    - You may look up the notes needed for this to work.
    - Additionally, you may choose to play a different, non-nursery rhyme song. It just so happens that nursery rhymes are typically short and simple.
"""

from adafruit_circuitplayground.express import cpx
import time

# Setup code goes here

notes = [
    262, 262, 392, 392, 440, 440, 392,
    349, 349, 330, 330, 294, 294, 262
]

durations = [
    0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 1,
    0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 1
]

while True:
    # Check if either button is pressed
    if cpx.button_a or cpx.button_b:

        # Play each note
        for i in range(len(notes)):
            cpx.play_tone(notes[i], durations[i])

        time.sleep(0.5)
