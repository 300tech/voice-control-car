"""Motor test — full direction sequence with OLED + console output."""

from utime import sleep

from motor_driver import (
    backward,
    forward,
    stop,
    turn_left,
    turn_left_backward,
    turn_right,
    turn_right_backward,
)
from oled_display import show

STEP_SEC = 0.5
PAUSE_SEC = 0.5

STEPS = (
    ("1/6 FWD both", forward),
    ("2/6 BACK both", backward),
    ("3/6 FWD left", turn_left),
    ("4/6 BACK right", turn_right_backward),
    ("5/6 FWD right", turn_right),
    ("6/6 BACK left", turn_left_backward),
)


def run_step(label, action):
    print(label)
    show("Motor Test", label, "%.1f sec" % STEP_SEC)
    action()
    sleep(STEP_SEC)
    stop()
    sleep(PAUSE_SEC)


show("Motor Test", "Starting...", "6 steps")
sleep(1)

for label, action in STEPS:
    run_step(label, action)

print("Done")
show("Motor Test", "Done", "All 6 steps")
