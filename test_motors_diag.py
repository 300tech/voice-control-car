"""Motor hardware diagnostic — OLED checklist + pin tests."""

from machine import Pin, PWM
from utime import sleep

from oled_display import show

m1 = Pin(21, Pin.OUT)
m2 = Pin(22, Pin.OUT)
buzzer = PWM(Pin(20))


def beep():
    buzzer.freq(880)
    buzzer.duty_u16(3000)
    sleep(0.15)
    buzzer.duty_u16(0)


def stop():
    m1.low()
    m2.low()


def set_pins(a, b):
    m1.value(a)
    m2.value(b)


CHECKLIST = (
    "1 Battery ON",
    "2 Jumper=DC MOTOR",
    "3 Motors wired",
    "4 Fresh AA cells",
)


show("Motor Diag", *CHECKLIST[:3])
sleep(4)

steps = (
    ("GP21 only", 1, 0),
    ("GP22 only", 0, 1),
    ("Both HIGH", 1, 1),
    ("Right turn", 1, 0),
    ("Left turn", 0, 1),
    ("Stop", 0, 0),
)

for label, a, b in steps:
    show("Motor Diag", label, "21=%d 22=%d" % (a, b), "Listen/feel")
    beep()
    set_pins(a, b)
    sleep(3)

stop()
show("Motor Diag", "Finished", "Any wheel move?", "Check checklist")
