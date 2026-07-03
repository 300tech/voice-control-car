"""Pico Bricks I2C motor driver at 0x22 (new module, July 2024+)."""

import motor_config as cfg
from i2c_bus import get_bus

_ADDR = 0x22
_driver = None


def _get():
    global _driver
    i2c = get_bus()
    if _driver is None:
        if _ADDR not in i2c.scan():
            raise OSError("Motor driver 0x22 not found on I2C bus")
        _driver = True
    return i2c


def _speed(base, trim):
    value = base + trim
    if value < 0:
        return 0
    if value > 255:
        return 255
    return value


def _dc(motor, speed, direction):
    i2c = _get()
    buf = bytearray(5)
    buf[0] = 0x26
    buf[1] = motor
    buf[2] = speed
    buf[3] = direction
    buf[4] = buf[1] ^ buf[2] ^ buf[3]
    i2c.writeto(_ADDR, buf)


def stop():
    _dc(1, 0, 0)
    _dc(2, 0, 0)


def forward(speed=None):
    if speed is None:
        speed = cfg.BASE_SPEED
    _dc(1, _speed(speed, cfg.M1_TRIM), cfg.M1_FWD_DIR)
    _dc(2, _speed(speed, cfg.M2_TRIM), cfg.M2_FWD_DIR)


def backward(speed=None):
    if speed is None:
        speed = cfg.BASE_SPEED
    _dc(1, _speed(speed, cfg.M1_TRIM), cfg.M1_BACK_DIR)
    _dc(2, _speed(speed, cfg.M2_TRIM), cfg.M2_BACK_DIR)


def turn_right(speed=None):
    if speed is None:
        speed = cfg.BASE_SPEED
    _dc(1, _speed(speed, cfg.M1_TRIM), cfg.M1_FWD_DIR)
    _dc(2, 0, 0)


def turn_left(speed=None):
    if speed is None:
        speed = cfg.BASE_SPEED
    _dc(1, 0, 0)
    _dc(2, _speed(speed, cfg.M2_TRIM), cfg.M2_FWD_DIR)


def turn_right_backward(speed=None):
    if speed is None:
        speed = cfg.BASE_SPEED
    _dc(1, _speed(speed, cfg.M1_TRIM), cfg.M1_BACK_DIR)
    _dc(2, 0, 0)


def turn_left_backward(speed=None):
    if speed is None:
        speed = cfg.BASE_SPEED
    _dc(1, 0, 0)
    _dc(2, _speed(speed, cfg.M2_TRIM), cfg.M2_BACK_DIR)
