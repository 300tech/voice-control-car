"""Shared I2C bus for OLED (0x3C) and motor driver (0x22).

Hardware I2C on GP4/GP5 works for both devices on Pico Bricks.
SoftI2C only sees the motor driver on this board.
"""

from machine import I2C, Pin

_bus = None


def get_bus():
    global _bus
    if _bus is None:
        _bus = I2C(0, sda=Pin(4), scl=Pin(5), freq=100000)
    return _bus
