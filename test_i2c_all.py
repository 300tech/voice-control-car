"""Try every I2C bus option for OLED on Pico Bricks."""

from machine import I2C, Pin, SoftI2C

import ssd1306


def probe(label, i2c):
    try:
        devices = i2c.scan()
    except OSError as err:
        print(label, "scan error:", err)
        return False

    print(label, "scan:", [hex(a) for a in devices])

    for payload in (b"\x00\xAE", b"\x80\xAE"):
        try:
            i2c.writeto(0x3C, payload)
            print(label, "write", payload, "OK")
        except OSError as err:
            print(label, "write", payload, "FAIL", err)

    try:
        oled = ssd1306.SSD1306_I2C(128, 64, i2c, addr=0x3C)
        oled.fill(0)
        oled.text(label[:12], 0, 0)
        oled.show()
        print(label, "FULL OLED OK")
        return True
    except OSError as err:
        print(label, "FULL OLED FAIL", err)
        return False


probe("Soft 40k", SoftI2C(scl=Pin(5), sda=Pin(4), freq=40000))
probe("Soft 100k", SoftI2C(scl=Pin(5), sda=Pin(4), freq=100000))
probe("HW 40k", I2C(0, sda=Pin(4), scl=Pin(5), freq=40000))
probe("HW 100k", I2C(0, sda=Pin(4), scl=Pin(5), freq=100000))
probe("HW 200k", I2C(0, sda=Pin(4), scl=Pin(5), freq=200000))
