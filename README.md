# Codex-Wokwi
Codex + Wokwi para simular practicas Raspberry PicoW

from machine import Pin
import time

# LEDs
led_pins = [11,10,9,8,7,6,5,4,3,2,28,27]
leds = [Pin(p, Pin.OUT) for p in led_pins]

# Keypad
rows = [Pin(26, Pin.OUT), Pin(22, Pin.OUT), Pin(21, Pin.OUT), Pin(20, Pin.OUT)]
cols = [Pin(19, Pin.IN, Pin.PULL_DOWN),
        Pin(18, Pin.IN, Pin.PULL_DOWN),
        Pin(17, Pin.IN, Pin.PULL_DOWN),
        Pin(16, Pin.IN, Pin.PULL_DOWN)]

keys = [
    ['1','2','3','A'],
    ['4','5','6','B'],
    ['7','8','9','C'],
    ['*','0','#','D']
]

def scan_keypad():
    for r in range(4):
        rows[r].high()
        for c in range(4):
            if cols[c].value():
                rows[r].low()
                return keys[r][c]
        rows[r].low()
    return None

def turn_on(index):
    leds[index].value(1)

def turn_off(index):
    leds[index].value(0)

while True:
    key = scan_keypad()

    if key:
        print("Tecla:", key)

        if key == '1':
            turn_on(0)
        elif key == '2':
            turn_on(1)
        elif key == '3':
            turn_on(2)
        elif key == '4':
            turn_on(3)
        elif key == '5':
            turn_on(4)
        elif key == '6':
            turn_on(5)
        elif key == '7':
            turn_on(6)
        elif key == '8':
            turn_on(7)
        elif key == '9':
            for i in range(8):
                turn_on(i)
        elif key == '0':
            for i in range(8):
                turn_off(i)
        elif key == 'A':
            turn_on(8)
        elif key == 'B':
            turn_on(9)
        elif key == 'C':
            turn_on(10)
        elif key == 'D':
            turn_on(11)
        elif key == '*':
            for i in range(8,12):
                turn_on(i)
        elif key == '#':
            for i in range(8,12):
                turn_off(i)

        time.sleep(0.3)



## Json Diagram

{
  "version": 1,
  "author": "Anderson Costa",
  "editor": "wokwi",
  "parts": [
    { "type": "wokwi-pi-pico-w", "id": "pico", "top": 118, "left": 348, "rotate": 90, "attrs": {} },
    {
      "type": "wokwi-resistor",
      "id": "rp1",
      "top": 349.55,
      "left": 19.2,
      "attrs": { "value": "1000" }
    },
    {
      "type": "wokwi-resistor",
      "id": "rp2",
      "top": 368.75,
      "left": 19.2,
      "attrs": { "value": "1000" }
    },
    {
      "type": "wokwi-resistor",
      "id": "rp3",
      "top": 426.35,
      "left": 19.2,
      "attrs": { "value": "1000" }
    },
    {
      "type": "wokwi-resistor",
      "id": "rp4",
      "top": 397.55,
      "left": 19.2,
      "attrs": { "value": "1000" }
    },
    { "type": "wokwi-membrane-keypad", "id": "keypad1", "top": -30.8, "left": -13.6, "attrs": {} },
    {
      "type": "wokwi-led",
      "id": "led1",
      "top": 20,
      "left": 420,
      "attrs": { "color": "blue", "label": "8" }
    },
    {
      "type": "wokwi-resistor",
      "id": "r1",
      "top": 90,
      "left": 415,
      "rotate": 90,
      "attrs": { "value": "220" }
    },
    {
      "type": "wokwi-led",
      "id": "led2",
      "top": 20,
      "left": 400,
      "attrs": { "color": "blue", "label": "7" }
    },
    {
      "type": "wokwi-resistor",
      "id": "r2",
      "top": 90,
      "left": 395,
      "rotate": 90,
      "attrs": { "value": "220" }
    },
    {
      "type": "wokwi-led",
      "id": "led3",
      "top": 20,
      "left": 380,
      "attrs": { "color": "blue", "label": "6" }
    },
    {
      "type": "wokwi-resistor",
      "id": "r3",
      "top": 90,
      "left": 375,
      "rotate": 90,
      "attrs": { "value": "220" }
    },
    {
      "type": "wokwi-led",
      "id": "led4",
      "top": 20,
      "left": 360,
      "attrs": { "color": "blue", "label": "5" }
    },
    {
      "type": "wokwi-resistor",
      "id": "r4",
      "top": 90,
      "left": 355,
      "rotate": 90,
      "attrs": { "value": "220" }
    },
    {
      "type": "wokwi-led",
      "id": "led5",
      "top": 20,
      "left": 340,
      "attrs": { "color": "blue", "label": "4" }
    },
    {
      "type": "wokwi-resistor",
      "id": "r5",
      "top": 90,
      "left": 335,
      "rotate": 90,
      "attrs": { "value": "220" }
    },
    {
      "type": "wokwi-led",
      "id": "led6",
      "top": 20,
      "left": 320,
      "attrs": { "color": "blue", "label": "3" }
    },
    {
      "type": "wokwi-resistor",
      "id": "r6",
      "top": 90,
      "left": 315,
      "rotate": 90,
      "attrs": { "value": "220" }
    },
    {
      "type": "wokwi-led",
      "id": "led7",
      "top": 20,
      "left": 300,
      "attrs": { "color": "blue", "label": "2" }
    },
    {
      "type": "wokwi-resistor",
      "id": "r7",
      "top": 90,
      "left": 295,
      "rotate": 90,
      "attrs": { "value": "220" }
    },
    {
      "type": "wokwi-led",
      "id": "led8",
      "top": 20,
      "left": 280,
      "attrs": { "color": "blue", "label": "1" }
    },
    {
      "type": "wokwi-resistor",
      "id": "r8",
      "top": 90,
      "left": 275,
      "rotate": 90,
      "attrs": { "value": "220" }
    },
    {
      "type": "wokwi-led",
      "id": "led9",
      "top": 20,
      "left": 440,
      "attrs": { "color": "red", "label": "A" }
    },
    {
      "type": "wokwi-resistor",
      "id": "r9",
      "top": 90,
      "left": 435,
      "rotate": 90,
      "attrs": { "value": "220" }
    },
    {
      "type": "wokwi-led",
      "id": "led10",
      "top": 20,
      "left": 460,
      "attrs": { "color": "red", "label": "B" }
    },
    {
      "type": "wokwi-resistor",
      "id": "r10",
      "top": 90,
      "left": 455,
      "rotate": 90,
      "attrs": { "value": "220" }
    },
    {
      "type": "wokwi-led",
      "id": "led11",
      "top": 20,
      "left": 480,
      "attrs": { "color": "red", "label": "C" }
    },
    {
      "type": "wokwi-resistor",
      "id": "r11",
      "top": 90,
      "left": 475,
      "rotate": 90,
      "attrs": { "value": "220" }
    },
    {
      "type": "wokwi-led",
      "id": "led12",
      "top": 20,
      "left": 500,
      "attrs": { "color": "red", "label": "D" }
    },
    {
      "type": "wokwi-resistor",
      "id": "r12",
      "top": 90,
      "left": 495,
      "rotate": 90,
      "attrs": { "value": "220" }
    }
  ],
  "connections": [
    [ "pico:GP0", "$serialMonitor:RX", "", [] ],
    [ "pico:GP1", "$serialMonitor:TX", "", [] ],
    [ "keypad1:C4", "pico:GP16", "green", [ "v15", "h132" ] ],
    [ "keypad1:C3", "pico:GP17", "green", [ "v25", "h182" ] ],
    [ "keypad1:C2", "pico:GP18", "green", [ "v35", "h204" ] ],
    [ "keypad1:C1", "pico:GP19", "green", [ "v45", "h222" ] ],
    [ "keypad1:R4", "pico:GP20", "green", [ "v55", "h240" ] ],
    [ "keypad1:R3", "pico:GP21", "green", [ "v65", "h260" ] ],
    [ "keypad1:R2", "pico:GP22", "green", [ "v75", "h286" ] ],
    [ "keypad1:R1", "pico:GP26", "green", [ "v85", "h299" ] ],
    [ "r1:1", "led1:A", "green", [ "h0" ] ],
    [ "r2:1", "led2:A", "green", [ "h0" ] ],
    [ "r3:1", "led3:A", "green", [ "h0" ] ],
    [ "r4:1", "led4:A", "green", [ "h0" ] ],
    [ "r5:1", "led5:A", "green", [ "h0" ] ],
    [ "r6:1", "led6:A", "green", [ "h0" ] ],
    [ "r7:1", "led7:A", "green", [ "h0" ] ],
    [ "r8:1", "led8:A", "green", [ "h0" ] ],
    [ "pico:GND.4", "led8:C", "black", [ "v-25", "h-22", "v-77", "h6" ] ],
    [ "pico:GND.4", "led7:C", "black", [ "v-25", "h-22", "v-77", "h6" ] ],
    [ "pico:GND.4", "led6:C", "black", [ "v-25", "h-22", "v-77", "h6" ] ],
    [ "pico:GND.4", "led5:C", "black", [ "v-25", "h-22", "v-77", "h6" ] ],
    [ "pico:GND.4", "led4:C", "black", [ "v-25", "h-22", "v-77", "h6" ] ],
    [ "pico:GND.4", "led3:C", "black", [ "v-25", "h-22", "v-77", "h6" ] ],
    [ "pico:GND.4", "led2:C", "black", [ "v-25", "h-22", "v-77", "h6" ] ],
    [ "pico:GND.4", "led1:C", "black", [ "v-25", "h-22", "v-77", "h6" ] ],
    [ "pico:GND.4", "led9:C", "black", [ "v-25", "h-22", "v-77", "h6" ] ],
    [ "pico:GND.4", "led10:C", "black", [ "v-25", "h-22", "v-77", "h6" ] ],
    [ "pico:GND.4", "led11:C", "black", [ "v-25", "h-22", "v-77", "h6" ] ],
    [ "pico:GND.4", "led12:C", "black", [ "v-25", "h-22", "v-77", "h6" ] ],
    [ "pico:GP4", "r1:2", "green", [ "v-28", "h10", "v-20" ] ],
    [ "pico:GP5", "r2:2", "green", [ "v-36", "h8" ] ],
    [ "pico:GP6", "r3:2", "green", [ "v-26", "h7" ] ],
    [ "pico:GP7", "r4:2", "green", [ "v-36", "h-3" ] ],
    [ "pico:GP8", "r5:2", "green", [ "v-33", "h-13" ] ],
    [ "pico:GP9", "r6:2", "green", [ "v-23", "h-14", "v-11", "h-10" ] ],
    [ "pico:GP10", "r7:2", "green", [ "v-22", "h-16", "v-9" ] ],
    [ "pico:GP11", "r8:2", "green", [ "v-12", "h-17", "v-24", "h-18" ] ],
    [ "r9:1", "led9:A", "green", [ "h0" ] ],
    [ "r10:1", "led10:A", "green", [ "h0" ] ],
    [ "r11:1", "led11:A", "green", [ "h0" ] ],
    [ "r12:1", "led12:A", "green", [ "h0" ] ],
    [ "pico:GP3", "r9:2", "green", [ "v-20", "h10", "v-20", "h20", "v-13" ] ],
    [ "pico:GP2", "r10:2", "green", [ "v-15", "h20", "v-15", "h20", "v-22" ] ],
    [ "pico:GP27", "r12:2", "green", [ "v165", "h152" ] ],
    [ "pico:GP28", "r11:2", "green", [ "v155", "h104" ] ],
    [ "rp1:2", "keypad1:R1", "green", [ "h8.4", "v-48" ] ],
    [ "rp2:2", "keypad1:R2", "green", [ "h18", "v-67.2" ] ],
    [ "rp4:2", "keypad1:R3", "green", [ "h27.6", "v-96" ] ],
    [ "rp3:2", "keypad1:R4", "green", [ "h37.2", "v-124.8" ] ],
    [ "rp1:1", "rp2:1", "red", [ "v0" ] ],
    [ "rp2:1", "rp4:1", "red", [ "v0" ] ],
    [ "rp4:1", "rp3:1", "red", [ "v0" ] ],
    [ "rp3:1", "pico:3V3", "red", [ "v19.2", "h417.15" ] ]
  ],
  "dependencies": {}
}
        
