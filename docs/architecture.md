# Architecture

## Overview
The firmware uses a polling loop with matrix scanning:
1. Drive one keypad row HIGH at a time.
2. Read four column inputs.
3. Map detected row/column to a key symbol.
4. Apply key-to-LED action.
5. Wait 300 ms for debouncing and repeat.

## Behavior map
- `1`..`8`: turn on corresponding blue LED.
- `9`: turn on all blue LEDs.
- `0`: turn off all blue LEDs.
- `A`,`B`,`C`,`D`: turn on corresponding red LED.
- `*`: turn on all red LEDs.
- `#`: turn off all red LEDs.

## Design notes
- The code intentionally preserves original one-shot actions (LED state is latched until another key changes it).
- Pin lists (`LED_PINS`, `ROW_PINS`, `COL_PINS`) centralize hardware mapping and simplify maintenance.
