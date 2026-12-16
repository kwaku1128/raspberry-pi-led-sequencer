# Raspberry Pi LED sequencer

Three LEDs light one at a time for half a second each. Seven passes produce 21 flashes in about 10.5 seconds.

This portfolio reconstruction follows my University of Cincinnati IT1080C Computer Networking lab. I completed the original circuit in class. This version adds a simulation mode, interrupt handling and automated tests. The original submission was unavailable.

## Try it without hardware

With Python 3, run the following from the project directory.

    python led_sequence.py --simulate
    python -m unittest discover -v

The tests check the complete pin order and timing requests, plus the off signal if playback is interrupted. They simulate output and do not verify the physical circuit.

## Run on a compatible Raspberry Pi

Use a board and Python environment that support RPi.GPIO. Disconnect power before wiring. Pin numbers below are physical header positions in BOARD mode.

| LED | Output | Return path |
| --- | --- | --- |
| 1 | Pin 7 to anode | Cathode through 270 Ω to ground |
| 2 | Pin 11 to anode | Cathode through 270 Ω to ground |
| 3 | Pin 13 to anode | Cathode through 270 Ω to ground |

Connect the common ground rail to pin 6. Check polarity and use a separate resistor for each LED. Restore power and run **python3 led_sequence.py**. The script releases the GPIO pins on exit.
