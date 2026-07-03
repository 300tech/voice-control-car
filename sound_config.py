"""Sound sensor wiring — Pico Bricks sound brick uses GP1."""

SOUND_PIN = 1

# GP1 = 1 when loud, GP1 = 0 when quiet (Pico Bricks clap project).
ACTIVE_HIGH = True

# First clap starts a window; count all claps inside it, then act (ms).
CLAP_WINDOW_MS = 2000

# How long the sensor must stay LOUD before one clap counts (ms).
MIN_LOUD_MS = 1

# How long each direction runs (ms).
PULSE_MS = 350

# Clap count -> direction.
CLAP_COMMANDS = {
    1: "forward",
    2: "backward",
    3: "left",
    4: "right",
    5: "stop",
}
