"""Forward-only motor test — both wheels, 0.5 sec."""

from utime import sleep

from motor_driver import forward, stop
from oled_display import show

print("FWD both wheels")
show("Motor Test", "FWD both", "0.5 sec")
forward()
sleep(0.5)
stop()
print("Done")
show("Motor Test", "Done")
