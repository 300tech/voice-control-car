"""Bluetooth test with OLED — shows commands from PicoBricks Go app."""

from machine import UART
from utime import sleep

from oled_display import show

uart = UART(0, baudrate=9600)

show("BT Test", "Pair HC-05", "Open PicoBricks", "Waiting...")

while True:
    if uart.any():
        raw = uart.readline()
        text = str(raw)
        show("BT Command", text[:16], text[16:32] if len(text) > 16 else "")
    sleep(0.05)
