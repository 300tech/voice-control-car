"""Test new Pico Bricks I2C motor controller at 0x22."""

from machine import Pin, SoftI2C
from utime import sleep

from oled_display import show

i2c = SoftI2C(scl=Pin(5), sda=Pin(4), freq=100000)
print("scan:", [hex(a) for a in i2c.scan()])


def dc(motor, speed, direction):
    buf = bytearray(5)
    buf[0] = 0x26
    buf[1] = motor
    buf[2] = speed
    buf[3] = direction
    buf[4] = buf[1] ^ buf[2] ^ buf[3]
    i2c.writeto(0x22, buf)


def stop():
    dc(1, 0, 0)
    dc(2, 0, 0)


if 0x22 not in i2c.scan():
    show("Motor I2C", "0x22 missing", "Check driver")
    raise SystemExit

show("Motor I2C", "Forward test", "Both motors")
dc(1, 200, 1)
dc(2, 200, 1)
sleep(3)
stop()
show("Motor I2C", "Done")
