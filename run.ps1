param(
    [Parameter(Position = 0)]
    [string]$Script = "test_motors.py",
    [string]$Port = "COM3"
)

Set-Location $PSScriptRoot

$commands = @{
    "motors"      = "test_motors.py"
    "fwd"         = "test_fwd.py"
    "motors-i2c"  = "test_motors_i2c.py"
    "gpio"        = "test_gpio.py"
    "bluetooth"   = "test_bluetooth.py"
    "sound-cal"   = "test_sound_cal.py"
    "sound"       = "test_sound.py"
    "sound-pulse" = "test_sound_pulse.py"
    "scan"        = "scan_i2c.py"
    "oled"        = "test_oled.py"
    "main"        = "main.py"
    "voice"       = "main.py"
}

if ($commands.ContainsKey($Script)) {
    $Script = $commands[$Script]
}

Write-Host "Running $Script on $Port (close Thonny first if the port is busy)..."
mpremote connect $Port mount . run $Script
