import json
from pathlib import Path
from dataclasses import dataclass, field


@dataclass
class SerialConfig:
    port: str = "/dev/ttyACM0"
    baudrate: int = 115200


@dataclass
class CalibrationConfig:
    min: int = 0
    max: int = 4095
    deadzone: int = 50
    invert: bool = False


@dataclass
class Config:
    serial: SerialConfig = field(default_factory=SerialConfig)
    calibration: CalibrationConfig = field(default_factory=CalibrationConfig)
    button_mapping: dict[str, str] = field(
        default_factory=lambda: {"button1": "A", "button2": "B"}
    )
    axis_mapping: dict[str, str] = field(
        default_factory=lambda: {"potentiometer": "left_stick_x"}
    )


def load_config(path: Path | None = None) -> Config:
    if path is None:
        path = Path(__file__).parent / "config.json"

    if not path.exists():
        return Config()

    with open(path) as f:
        data = json.load(f)

    serial_data = data.get("serial", {})
    serial_config = SerialConfig(
        port=serial_data.get("port", "/dev/ttyACM0"),
        baudrate=serial_data.get("baudrate", 115200),
    )

    cal_data = data.get("calibration", {}).get("potentiometer", {})
    calibration_config = CalibrationConfig(
        min=cal_data.get("min", 0),
        max=cal_data.get("max", 4095),
        deadzone=cal_data.get("deadzone", 50),
        invert=cal_data.get("invert", False),
    )

    return Config(
        serial=serial_config,
        calibration=calibration_config,
        button_mapping=data.get("buttonMapping", {"button1": "A", "button2": "B"}),
        axis_mapping=data.get(
            "axisMapping", {"potentiometer": "left_stick_x"}
        ),
    )
