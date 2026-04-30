# Pico W Keypad + LED Controller (Wokwi)

This project runs on **Raspberry Pi Pico W** in Wokwi using **MicroPython**. It scans a 4x4 membrane keypad and controls 12 LEDs with the same behavior as the original sketch.

## Repository structure
- `src/main.py` - MicroPython firmware.
- `diagram.json` - Wokwi hardware diagram (Pico W + keypad + LEDs).
- `docs/wiring.md` - GPIO and wiring map.
- `docs/architecture.md` - runtime logic and behavior.

## GPIO mapping summary
- Keypad rows: GP26, GP22, GP21, GP20
- Keypad columns: GP19, GP18, GP17, GP16
- Blue LEDs (1..8): GP11..GP4 (mapped by firmware index)
- Red LEDs (A..D): GP3, GP2, GP28, GP27

See full mapping in `docs/wiring.md`.

## How to run in Wokwi
1. Open this folder as a Wokwi project.
2. Ensure `diagram.json` is at repository root.
3. Ensure `src/main.py` is loaded as `main.py` in the MicroPython filesystem.
4. Start simulation.
5. Press keypad buttons and monitor UART output (`Tecla: X`) in Serial Monitor.

## Circuit operation
- The keypad is wired as a matrix: firmware energizes rows and reads columns.
- On key press detection, firmware executes the key action and updates LED outputs.
- A 300ms delay provides basic debouncing and prevents repeated triggers.

## Diferencia entre español e ingles
| Idioma   | Resultado            |
|----------|----------------------|
| Español  | Bueno                |
| Inglés   | Más técnico          |
| Inglés   | Mejor estructura     |
| Inglés   | Mejor documentación  |

Conclusión:

CODEX responde mejor en inglés.

## Conclusion
El uso de herramientas de inteligencia artificial como CODEX representa una gran ventaja en el área tecnológica y educativa. En esta actividad se utilizó CODEX para documentar una práctica electrónica basada en Raspberry Pi Pico W, teclado matricial y LEDs programados con MicroPython.

Primero se analizó un proyecto realizado en Wokwi. Posteriormente se detectó que el código original estaba en lenguaje Arduino C++, por lo que fue necesario convertirlo a MicroPython para cumplir con los requisitos de la práctica. CODEX ayudó a reorganizar la estructura del repositorio, generar documentación técnica y explicar el funcionamiento del hardware.

Una ventaja importante es que CODEX agiliza la creación de archivos README, diagramas lógicos y documentación profesional. Sin embargo, una limitante observada es que CODEX no interpreta imágenes directamente, por lo tanto fue necesario utilizar ChatGPT para describir el circuito electrónico mostrado en pantalla.

También se comparó el uso en español e inglés. Se observó que al usar prompts en inglés los resultados fueron más detallados y técnicos, debido a que muchos modelos fueron entrenados mayormente en ese idioma.

En conclusión, CODEX es una excelente herramienta de apoyo para estudiantes de electrónica y programación, ya que permite ahorrar tiempo en documentación, organización de proyectos y mejora de código fuente.
