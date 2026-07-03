"""Test custom batched OLED driver on hardware I2C."""

from machine import I2C, Pin

import framebuf
from utime import sleep_ms

WIDTH = 128
HEIGHT = 64
ADDR = 0x3C

i2c = I2C(0, sda=Pin(4), scl=Pin(5), freq=100000)
print("scan:", [hex(a) for a in i2c.scan()])


def writeto(data):
    for _attempt in range(6):
        try:
            i2c.writeto(ADDR, data)
            return
        except OSError as err:
            last = err
            sleep_ms(20)
    raise last


class Oled(framebuf.FrameBuffer):
    def __init__(self):
        self.buffer = bytearray(WIDTH * HEIGHT // 8)
        super().__init__(self.buffer, WIDTH, HEIGHT, framebuf.MONO_VLSB)
        writeto(
            b"\x00"
            + bytes(
                [
                    0xAE,
                    0xD5,
                    0x80,
                    0xA8,
                    0x3F,
                    0xD3,
                    0x00,
                    0x40,
                    0x8D,
                    0x14,
                    0x20,
                    0x00,
                    0xA1,
                    0xC8,
                    0xDA,
                    0x12,
                    0x81,
                    0xCF,
                    0xD9,
                    0xF1,
                    0xDB,
                    0x40,
                    0xA4,
                    0xA6,
                    0xAF,
                ]
            )
        )
        sleep_ms(10)

    def show(self):
        writeto(b"\x00" + bytes([0x21, 0, WIDTH - 1, 0x22, 0, 7]))
        start = 0
        buf = self.buffer
        while start < len(buf):
            end = start + 32
            writeto(b"\x40" + buf[start:end])
            start = end


oled = Oled()
oled.fill(0)
oled.text("HW I2C OK", 0, 0)
oled.show()
print("SUCCESS")
