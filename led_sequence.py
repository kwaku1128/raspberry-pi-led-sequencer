"""Reconstruction of the three-LED Raspberry Pi lab."""
from argparse import ArgumentParser
from time import sleep

PINS = (7, 11, 13)  # Physical header numbers (BOARD mode)


def sequence(write, pause=sleep, cycles=7, delay=0.5):
    for _ in range(cycles):
        for pin in PINS:
            write(pin, True)
            try:
                pause(delay)
            finally:
                write(pin, False)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--simulate", action="store_true", help="Print events without hardware")
    args = parser.parse_args()
    if args.simulate:
        sequence(lambda pin, on: print(f"Pin {pin} {'on' if on else 'off'}"))
        return

    import RPi.GPIO as gpio
    gpio.setmode(gpio.BOARD)
    try:
        for pin in PINS:
            gpio.setup(pin, gpio.OUT, initial=gpio.LOW)
        sequence(gpio.output)
    finally:
        gpio.cleanup()


if __name__ == "__main__":
    main()
