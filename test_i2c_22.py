"""Probe device 0x22 and retry OLED after enabling it."""

from machine import I2C, Pin

i2c = I2C(0, sda=Pin(4), scl=Pin(5), freq=100000)
print("scan:", [hex(a) for a in i2c.scan()])

for value in (0xFF, 0x00, 0x01, 0x04, 0x08):
    try:
        i2c.writeto(0x22, bytes([value]))
        print("wrote 0x22 =", hex(value), "OK")
        try:
            i2c.writeto(0x3C, b"\x00\xAE")
            print("  then 0x3C cmd OK")
        except OSError as err:
            print("  then 0x3C cmd FAIL", err)
    except OSError as err:
        print("wrote 0x22 =", hex(value), "FAIL", err)
