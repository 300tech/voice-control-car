"""Minimal SSD1306 driver using shared hardware I2C bus."""

import framebuf
from utime import sleep_ms

from i2c_bus import get_bus

WIDTH = 128
HEIGHT = 64
_ADDR = 0x3C

_oled = None


def _writeto(i2c, data):
    last_error = None
    for _attempt in range(6):
        try:
            i2c.writeto(_ADDR, data)
            return
        except OSError as err:
            last_error = err
            sleep_ms(20)
    if last_error is not None:
        raise last_error
    raise OSError("OLED write failed")


class _Oled(framebuf.FrameBuffer):
    def __init__(self, i2c):
        self.i2c = i2c
        self.buffer = bytearray(WIDTH * HEIGHT // 8)
        super().__init__(self.buffer, WIDTH, HEIGHT, framebuf.MONO_VLSB)
        self._init_display()

    def _init_display(self):
        _writeto(
            self.i2c,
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
            ),
        )
        sleep_ms(10)

    def show(self):
        _writeto(self.i2c, b"\x00" + bytes([0x21, 0, WIDTH - 1, 0x22, 0, 7]))
        start = 0
        buf = self.buffer
        while start < len(buf):
            end = start + 32
            _writeto(self.i2c, b"\x40" + buf[start:end])
            start = end


def _init():
    global _oled
    if _oled is not None:
        return

    i2c = get_bus()
    for _attempt in range(6):
        try:
            _oled = _Oled(i2c)
            return
        except OSError:
            _oled = None
            sleep_ms(100)

    raise OSError("OLED init failed on GP4/GP5")


def ready():
    return _oled is not None


# 5x7 digit glyphs (5 bits per row, MSB = left pixel).
_DIGITS = (
    (0x0E, 0x11, 0x11, 0x11, 0x11, 0x11, 0x0E),
    (0x04, 0x0C, 0x04, 0x04, 0x04, 0x04, 0x0E),
    (0x0E, 0x11, 0x01, 0x06, 0x08, 0x10, 0x1F),
    (0x0E, 0x11, 0x01, 0x06, 0x01, 0x11, 0x0E),
    (0x02, 0x06, 0x0A, 0x12, 0x1F, 0x02, 0x02),
    (0x1F, 0x10, 0x1E, 0x01, 0x01, 0x11, 0x0E),
    (0x06, 0x08, 0x10, 0x1E, 0x11, 0x11, 0x0E),
    (0x1F, 0x01, 0x02, 0x04, 0x08, 0x08, 0x08),
    (0x0E, 0x11, 0x11, 0x0E, 0x11, 0x11, 0x0E),
    (0x0E, 0x11, 0x11, 0x0F, 0x01, 0x02, 0x0C),
)


def _draw_scaled_digit(fb, digit, x, y, scale):
    rows = _DIGITS[digit]
    for row_i, row in enumerate(rows):
        for col in range(5):
            if row & (0x10 >> col):
                fb.fill_rect(x + col * scale, y + row_i * scale, scale, scale, 1)


def _number_width(digit_count, scale):
    char_w = 5 * scale
    gap = scale
    return digit_count * char_w + (digit_count - 1) * gap


def _draw_scaled_number_at(fb, value, y, scale):
    text = str(value)
    char_w = 5 * scale
    gap = scale
    x = (WIDTH - _number_width(len(text), scale)) // 2
    for i, ch in enumerate(text):
        if "0" <= ch <= "9":
            _draw_scaled_digit(fb, ord(ch) - 48, x + i * (char_w + gap), y, scale)


def _draw_countdown_at(fb, ms_left, y, scale):
    if ms_left < 0:
        ms_left = 0
    sec = ms_left // 1000
    tenth = (ms_left % 1000) // 100
    char_w = 5 * scale
    gap = scale
    sec_text = str(sec)
    total_w = (
        _number_width(len(sec_text), scale)
        + gap
        + scale
        + gap
        + char_w
    )
    x = (WIDTH - total_w) // 2
    for i, ch in enumerate(sec_text):
        _draw_scaled_digit(fb, ord(ch) - 48, x + i * (char_w + gap), y, scale)
    x += _number_width(len(sec_text), scale) + gap
    fb.fill_rect(x, y + 5 * scale - scale, scale, scale, 1)
    x += scale + gap
    _draw_scaled_digit(fb, tenth, x, y, scale)


def _draw_window_progress(fb, ms_left, window_ms):
    if window_ms <= 0:
        return
    if ms_left < 0:
        ms_left = 0
    bar_w = (ms_left * (WIDTH - 4)) // window_ms
    fb.fill_rect(0, 0, WIDTH, 4, 0)
    if bar_w > 0:
        fb.fill_rect(2, 1, bar_w, 2, 1)


def show_clap_counter(count, ms_left, window_ms=1500):
    """Large clap count plus countdown timer for the active window."""
    global _oled
    try:
        _init()
        _oled.fill(0)
        _draw_window_progress(_oled, ms_left, window_ms)

        _oled.text("CLAPS", 0, 6)
        _draw_scaled_number_at(_oled, count, 10, 3)

        _oled.text("TIME", 0, 34)
        _draw_countdown_at(_oled, ms_left, 40, 3)
        _oled.show()
        return True
    except OSError as err:
        _oled = None
        print("[display] clap", count, ms_left)
        print("OLED error:", err)
        return False


def show(title, *lines):
    global _oled
    try:
        _init()
        _oled.fill(0)
        _oled.text(str(title)[:16], 0, 0)
        y = 16
        for line in lines[:3]:
            _oled.text(str(line)[:16], 0, y)
            y += 16
        _oled.show()
        return True
    except OSError as err:
        _oled = None
        print("[display]", title, *lines)
        print("OLED error:", err)
        return False


def clear():
    show("", "")
