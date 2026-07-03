from machine import Pin, SoftI2C

i2c = SoftI2C(scl=Pin(5), sda=Pin(4), freq=100000)
print("scan:", [hex(a) for a in i2c.scan()])

for payload in (b"\x00\xAE", b"\x80\xAE", b"\x40\x00"):
    try:
        i2c.writeto(0x3C, payload)
        print("OK", payload)
    except OSError as err:
        print("FAIL", payload, err)
