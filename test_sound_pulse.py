"""Clap patterns = directions. See sound_config.py to change mapping."""

from utime import sleep_ms, ticks_diff, ticks_ms

import sound_config as cfg
from motor_driver import forward, stop
from oled_display import show, show_clap_counter
from sound_actions import beep, pulse_command
from sound_clap_counter import ClapCounter, command_for_clap_count
from sound_sensor import ClapCycle, label, read

print("Clap commands:", cfg.CLAP_COMMANDS)
print("Clap window: %d ms" % cfg.CLAP_WINDOW_MS)

show("Sound Pulse", "Motor check", "0.2 sec")
forward()
sleep_ms(200)
stop()
beep()

counter = ClapCounter()
cycle = ClapCycle()
display_at = 0

show("Sound Pulse", "1=fwd 2=back", "3=L 4=R 5=stop")


def run_command(count):
    name = command_for_clap_count(count)
    if name:
        pulse_command(name)
    else:
        show("Sound Pulse", "%d claps?" % count, "no mapping")
        print("No command for", count, "claps")


while True:
    raw = read()
    now = ticks_ms()

    if cycle.update(raw):
        counter.add_clap(now)
        print("Clap #%d" % counter.count)
        beep()

    ready = counter.check_ready(now)
    if ready is not None:
        run_command(ready)

    if ticks_diff(now, display_at) >= 150:
        display_at = now
        if counter.active:
            show_clap_counter(
                counter.count,
                counter.window_left_ms,
                cfg.CLAP_WINDOW_MS,
            )
        else:
            show(
                "Sound Pulse",
                "GP%d %s" % (raw, label(raw)),
                "clap pattern",
            )

    sleep_ms(2)
