"""Count claps inside a fixed time window, then map to a command."""

from utime import ticks_diff, ticks_ms

import sound_config as cfg


class ClapCounter:
    def __init__(self):
        self.count = 0
        self.window_start_ms = 0
        self.active = False

    def reset(self):
        self.count = 0
        self.window_start_ms = 0
        self.active = False

    @property
    def window_left_ms(self):
        if not self.active:
            return 0
        elapsed = ticks_diff(ticks_ms(), self.window_start_ms)
        remaining = cfg.CLAP_WINDOW_MS - elapsed
        if remaining < 0:
            return 0
        return remaining

    def add_clap(self, now_ms):
        if not self.active:
            self.active = True
            self.window_start_ms = now_ms
            self.count = 1
            return
        self.count += 1

    def check_ready(self, now_ms):
        if not self.active:
            return None
        if ticks_diff(now_ms, self.window_start_ms) >= cfg.CLAP_WINDOW_MS:
            finished = self.count
            self.reset()
            return finished
        return None


def command_for_clap_count(count):
    return cfg.CLAP_COMMANDS.get(count)
