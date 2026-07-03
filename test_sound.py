"""Clap toggles drive on/off — one full clap cycle = quiet->loud->quiet."""

from utime import sleep_ms, ticks_diff, ticks_ms

import sound_config as cfg
from motor_driver import forward, stop
from oled_display import show
from sound_actions import beep
from sound_sensor import ClapCycle, label, read

print("Sound drive — clap to start/stop")

show("Sound Car", "Motor check", "0.2 sec")
forward()
sleep_ms(200)
stop()
beep()

moving = False
cycle = ClapCycle()
display_at = 0

while True:
    raw = read()
    now = ticks_ms()

    if ticks_diff(now, display_at) >= 150:
        display_at = now
        state = "GO" if moving else "stop"
        show("Sound Car", "GP%d %s" % (cfg.SOUND_PIN, label(raw)), state)

    if cycle.update(raw):
        moving = not moving
        beep()
        if moving:
            print("Clap -> FORWARD")
            show("Sound Car", "FORWARD", "clap = stop")
            forward()
        else:
            print("Clap -> STOP")
            show("Sound Car", "STOP", "clap = go")
            stop()

    sleep_ms(2)
