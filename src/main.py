"""Raspberry Pi Pico W keypad-to-LED controller (MicroPython).

Behavior preserved from the original sketch:
- 4x4 membrane keypad is scanned continuously.
- Numeric keys 1..8 turn on blue LEDs 1..8.
- Key 9 turns on all blue LEDs.
- Key 0 turns off all blue LEDs.
- A/B/C/D control red LEDs A/B/C/D.
- * turns on all red LEDs.
- # turns off all red LEDs.
"""

from machine import Pin
import time

# LED order is kept intentionally to preserve original index-based behavior.
LED_PINS = [11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 28, 27]
LEDS = [Pin(pin, Pin.OUT) for pin in LED_PINS]

# Keypad matrix pin mapping (R1..R4 and C1..C4 as wired in diagram.json)
ROW_PINS = [26, 22, 21, 20]
COL_PINS = [19, 18, 17, 16]

ROWS = [Pin(pin, Pin.OUT) for pin in ROW_PINS]
COLS = [Pin(pin, Pin.IN, Pin.PULL_DOWN) for pin in COL_PINS]

KEYMAP = [
    ["1", "2", "3", "A"],
    ["4", "5", "6", "B"],
    ["7", "8", "9", "C"],
    ["*", "0", "#", "D"],
]


def scan_keypad():
    """Return one pressed key symbol or None if no key is detected."""
    for r in range(4):
        ROWS[r].high()
        for c in range(4):
            if COLS[c].value():
                ROWS[r].low()
                return KEYMAP[r][c]
        ROWS[r].low()
    return None


def turn_on(index):
    LEDS[index].value(1)


def turn_off(index):
    LEDS[index].value(0)


while True:
    key = scan_keypad()

    if key:
        print("Tecla:", key)

        if key == "1":
            turn_on(0)
        elif key == "2":
            turn_on(1)
        elif key == "3":
            turn_on(2)
        elif key == "4":
            turn_on(3)
        elif key == "5":
            turn_on(4)
        elif key == "6":
            turn_on(5)
        elif key == "7":
            turn_on(6)
        elif key == "8":
            turn_on(7)
        elif key == "9":
            for i in range(8):
                turn_on(i)
        elif key == "0":
            for i in range(8):
                turn_off(i)
        elif key == "A":
            turn_on(8)
        elif key == "B":
            turn_on(9)
        elif key == "C":
            turn_on(10)
        elif key == "D":
            turn_on(11)
        elif key == "*":
            for i in range(8, 12):
                turn_on(i)
        elif key == "#":
            for i in range(8, 12):
                turn_off(i)

        # Debounce delay (preserved behavior)
        time.sleep(0.3)
