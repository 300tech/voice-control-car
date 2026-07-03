"""GPIO test with OLED — blinks LED and toggles motor pins."""

from machine import Pin
from utime import sleep

from oled_display import show

led = Pin(25, Pin.OUT)
m1 = Pin(21, Pin.OUT)
m2 = Pin(22, Pin.OUT)

show("GPIO Test", "Watch Pico LED", "blink 5 times")

for i in range(5):
    led.high()
    m1.high()
    m2.high()
    show("GPIO Test", "ON  pin21=1", "pin22=1", "step %d/5" % (i + 1))
    sleep(1)

    led.low()
    m1.low()
    m2.low()
    show("GPIO Test", "OFF pin21=0", "pin22=0", "step %d/5" % (i + 1))
    sleep(1)

show("GPIO Test", "Done")
