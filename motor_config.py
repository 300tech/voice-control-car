"""Tune these if the car curves instead of driving straight."""

BASE_SPEED = 200

# Direction bit for each motor when driving forward (0 or 1).
M1_FWD_DIR = 0
M2_FWD_DIR = 1

# Direction bit for each motor when driving backward (0 or 1).
M1_BACK_DIR = 1
M2_BACK_DIR = 0

# Extra speed per motor (0-255). If car pulls LEFT, raise M2_TRIM.
M1_TRIM = 0
M2_TRIM = 0
