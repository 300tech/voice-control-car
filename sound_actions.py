"""Buzzer + directional motor pulses."""

from machine import Pin, PWM
from utime import sleep_ms

import sound_config as cfg
from motor_driver import backward, forward, stop, turn_left, turn_right
from oled_display import show

_ACTIONS = {
    "forward": forward,
    "backward": backward,
    "left": turn_left,
    "right": turn_right,
    "stop": stop,
}


def beep():
    buzzer = PWM(Pin(20))
    buzzer.freq(880)
    buzzer.duty_u16(3500)
    sleep_ms(120)
    buzzer.duty_u16(0)


def pulse_command(name):
    action = _ACTIONS.get(name)
    if action is None:
        show("Sound", "Unknown", name)
        print("Unknown command:", name)
        return

    label = name.upper()
    show("Sound", label, str(cfg.PULSE_MS) + "ms")
    print("%s -> %s %d ms" % ("CLAP", label, cfg.PULSE_MS))
    beep()
    action()
    sleep_ms(cfg.PULSE_MS)
    stop()
    show("Sound", "Listening", help_line())


def help_line():
    parts = []
    for count in sorted(cfg.CLAP_COMMANDS):
        parts.append("%d=%s" % (count, cfg.CLAP_COMMANDS[count][:4]))
    return " ".join(parts[:2])
