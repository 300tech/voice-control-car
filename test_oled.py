from oled_display import show

if show("OLED OK", "HW I2C", "GP4/GP5"):
    print("OLED test OK")
else:
    print("OLED test FAILED")
