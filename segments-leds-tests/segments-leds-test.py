PINS = [9, 8, 13, 17, 11, 12]  # GPIOs para A, C, D, E, F, G (sin B)

from gpiozero import LED
from time import sleep

leds = [LED(p, active_high=False) for p in PINS]

print("Se iluminará cada GPIO 2 s; anota qué letra ves.")
sleep(2)

for gpio, led in zip(PINS, leds):
    led.on()
    print(f"GPIO {gpio} encendido…")
    sleep(2)
    led.off()

print("Fin del barrido.")
