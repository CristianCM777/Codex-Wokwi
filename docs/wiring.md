# Wiring (Raspberry Pi Pico W)

## Keypad (4x4 matrix)
- Rows (outputs):
  - R1 -> GP26
  - R2 -> GP22
  - R3 -> GP21
  - R4 -> GP20
- Columns (inputs with pull-down):
  - C1 -> GP19
  - C2 -> GP18
  - C3 -> GP17
  - C4 -> GP16

## LEDs
### Blue LEDs (numeric group)
- LED1 (label "1") -> GP11 through 220Ω
- LED2 (label "2") -> GP10 through 220Ω
- LED3 (label "3") -> GP9 through 220Ω
- LED4 (label "4") -> GP8 through 220Ω
- LED5 (label "5") -> GP7 through 220Ω
- LED6 (label "6") -> GP6 through 220Ω
- LED7 (label "7") -> GP5 through 220Ω
- LED8 (label "8") -> GP4 through 220Ω

### Red LEDs (A/B/C/D group)
- LED A -> GP3 through 220Ω
- LED B -> GP2 through 220Ω
- LED C -> GP28 through 220Ω
- LED D -> GP27 through 220Ω

All LED cathodes are tied to GND.
