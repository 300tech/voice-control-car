"""Find I2C devices on common Pico / Pico Bricks wirings."""

from machine import I2C, Pin, SoftI2C

# (kind, i2c_id, sda, scl, label)
CONFIGS = (
    ("hw", 0, 4, 5, "Pico Bricks onboard (use this)"),
    ("soft", None, 4, 5, "SoftI2C GP4/GP5"),
    ("hw", 1, 14, 15, "I2C1 / car expansion"),
)

print("Scanning I2C buses...\n")

found = False
for kind, bus_id, sda, scl, label in CONFIGS:
    try:
        if kind == "soft":
            i2c = SoftI2C(scl=Pin(scl), sda=Pin(sda), freq=100000)
            bus_label = "SoftI2C"
        else:
            i2c = I2C(bus_id, sda=Pin(sda), scl=Pin(scl), freq=100000)
            bus_label = "I2C(%d)" % bus_id
        devices = i2c.scan()
        hex_addrs = ["0x%02X" % a for a in devices]
        print("%s SDA=GP%d SCL=GP%d  [%s]" % (bus_label, sda, scl, label))
        if devices:
            print("  devices:", ", ".join(hex_addrs))
            if 0x3C in devices or 0x3D in devices:
                print("  ^ OLED likely here")
                found = True
        else:
            print("  devices: none")
    except OSError as err:
        print("SDA=GP%d SCL=GP%d  [%s]" % (sda, scl, label))
        print("  error:", err)
    print()

if not found:
    print("No OLED at 0x3C/0x3D found.")
    print("Check SDA/SCL wires and that the display has power.")
