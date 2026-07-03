"""Read Pico Bricks sound / microphone module."""

from machine import Pin
from utime import ticks_diff, ticks_ms

import sound_config as cfg

_sensor = Pin(cfg.SOUND_PIN, Pin.IN)


def read():
    return _sensor.value()


def is_loud(raw=None):
    if raw is None:
        raw = read()
    if cfg.ACTIVE_HIGH:
        return raw == 1
    return raw == 0


def label(raw=None):
    return "LOUD" if is_loud(raw) else "quiet"


class ClapCycle:
    """One clap = loud for MIN_LOUD_MS, then back to quiet."""

    def __init__(self):
        self.in_clap = False
        self.loud_since_ms = 0

    def update(self, raw):
        loud = is_loud(raw)
        now = ticks_ms()

        if not self.in_clap and loud:
            self.in_clap = True
            self.loud_since_ms = now
            return False

        if self.in_clap and not loud:
            self.in_clap = False
            if ticks_diff(now, self.loud_since_ms) >= cfg.MIN_LOUD_MS:
                return True
            return False

        return False
