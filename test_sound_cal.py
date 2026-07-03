"""Show live sound sensor readings on OLED + console."""

from machine import Pin
from utime import sleep_ms

import sound_config as cfg
from oled_display import show
from sound_sensor import is_loud, read

_gp0 = Pin(0, Pin.IN)
_gp1 = Pin(1, Pin.IN)

print("Sound cal — clap and watch GP1. Ctrl+C to stop.")
print("Pico Bricks sound brick uses GP1 (not GP0).")

while True:
    raw = read()
    label = "LOUD" if is_loud(raw) else "quiet"
    line = "GP%d = %d" % (cfg.SOUND_PIN, raw)
    print(line, label, "| GP0=%d GP1=%d" % (_gp0.value(), _gp1.value()))
    show("Sound Cal", line, label, "GP0=%d" % _gp0.value())
    sleep_ms(200)
