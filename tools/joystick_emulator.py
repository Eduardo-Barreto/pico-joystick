#!/usr/bin/env python3
import argparse
import signal
from pathlib import Path

from config_loader import load_config
from serial_reader import SerialReader
from calibration import calibrate, to_gamepad_range


def parse_args():
    parser = argparse.ArgumentParser(description="Pico Joystick Emulator")
    parser.add_argument(
        "-c", "--config",
        type=Path,
        default=None,
        help="Path to config.json file"
    )
    parser.add_argument(
        "-p", "--port",
        type=str,
        default=None,
        help="Serial port (overrides config)"
    )
    parser.add_argument(
        "-d", "--debug",
        action="store_true",
        help="Debug mode (print only, no gamepad)"
    )
    return parser.parse_args()


def main():
    args = parse_args()
    config = load_config(args.config)

    if args.port:
        config.serial.port = args.port

    print(f"Connecting to {config.serial.port}...")
    reader = SerialReader(config.serial.port, config.serial.baudrate)

    gamepad = None
    if not args.debug:
        from gamepad_controller import GamepadController

        def on_vibration(intensity):
            print(f"[VIBRATION] intensity={intensity}")
            reader.send_vibration(intensity)

        gamepad = GamepadController(config.button_mapping, config.axis_mapping, on_vibration)

    running = True

    def signal_handler(_sig, _frame):
        nonlocal running
        running = False

    signal.signal(signal.SIGINT, signal_handler)

    mode = "DEBUG" if args.debug else "GAMEPAD"
    print(f"[{mode}] Joystick emulator started. Press Ctrl+C to exit.")
    print(f"Button mapping: {config.button_mapping}")
    print(f"Axis mapping: {config.axis_mapping}\n")

    last_state = None

    try:
        while running:
            state = reader.read_packet()
            if state is None:
                continue

            calibrated = calibrate(state.potentiometer, config.calibration)
            axis_value = to_gamepad_range(calibrated)

            if args.debug:
                if last_state != (state.potentiometer, state.buttons, axis_value):
                    btn1 = "X" if state.buttons & 0x01 else "-"
                    btn2 = "X" if state.buttons & 0x02 else "-"
                    print(f"POT: {state.potentiometer:4d} | CAL: {calibrated:+.2f} | AXIS: {axis_value:+6d} | BTN: [{btn1}][{btn2}]")
                    last_state = (state.potentiometer, state.buttons, axis_value)
            else:
                gamepad.update(axis_value, state.buttons)

    finally:
        print("\nShutting down...")
        if gamepad:
            gamepad.close()
        reader.close()


if __name__ == "__main__":
    main()
