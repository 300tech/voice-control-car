"""Raw I2C writes to 0x3C to see what the display accepts."""

from machine import I2C, Pin

i2c = I2C(0, sda=Pin(4), scl=Pin(5), freq=100000)
print("scan:", [hex(a) for a in i2c.scan()])

tests = (
    (b"\x00\xAE", "SSD1306 display off"),
    (b"\x80\xAE", "SSD1306 cmd prefix 0x80"),
    (b"\x00\xA8\x3F", "SSD1306 mux ratio"),
)

for payload, label in tests:
    try:
        i2c.writeto(0x3C, payload)
        print("OK ", label, payload)
    except OSError as err:
        print("FAIL", label, err)

# SH1106-style
try:
    i2c.writeto(0x3C, b"\x00\xAE")
    i2c.writeto(0x3C, b"\x00\xA8\x3F")
    print("SH1106 basic cmds OK")
except OSError as err:
    print("SH1106 basic cmds FAIL", err)
