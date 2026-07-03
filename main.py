"""Voice control car — phone app / HC-05 sends commands over UART."""

from machine import UART
from utime import sleep

from motor_driver import backward, forward, stop, turn_left, turn_right
from oled_display import show

uart = UART(0, baudrate=9600)

show("Voice Car", "Pair HC-05", "Open PicoBricks Go")


def handle(cmd):
    if not cmd:
        return

    text = str(cmd)
    print("Command:", text)
    show("Voice Car", text[:16])

    c = cmd[:1].upper() if cmd else b""

    if c == b"F":
        forward()
    elif c == b"B":
        backward()
    elif c == b"R":
        turn_right()
    elif c == b"L":
        turn_left()
    elif c == b"S":
        stop()


while True:
    sleep(0.05)
    if uart.any():
        handle(uart.readline())
