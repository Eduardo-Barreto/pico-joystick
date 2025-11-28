from config_loader import CalibrationConfig


def calibrate(raw_value: int, config: CalibrationConfig) -> float:
    range_size = config.max - config.min
    if range_size == 0:
        return 0.0

    normalized = (raw_value - config.min) / range_size
    normalized = max(0.0, min(1.0, normalized))

    centered = (normalized * 2.0) - 1.0

    if config.invert:
        centered = -centered

    deadzone_normalized = config.deadzone / (range_size / 2)
    if abs(centered) < deadzone_normalized:
        return 0.0

    if centered > 0:
        return (centered - deadzone_normalized) / (1.0 - deadzone_normalized)
    return (centered + deadzone_normalized) / (1.0 - deadzone_normalized)


def to_gamepad_range(value: float) -> int:
    scaled = int(value * 32767)
    return max(-32768, min(32767, scaled))
