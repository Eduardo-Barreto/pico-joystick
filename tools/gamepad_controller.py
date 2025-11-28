import vgamepad as vg

BUTTON_MAP = {
    "A": vg.XUSB_BUTTON.XUSB_GAMEPAD_A,
    "B": vg.XUSB_BUTTON.XUSB_GAMEPAD_B,
    "X": vg.XUSB_BUTTON.XUSB_GAMEPAD_X,
    "Y": vg.XUSB_BUTTON.XUSB_GAMEPAD_Y,
    "LB": vg.XUSB_BUTTON.XUSB_GAMEPAD_LEFT_SHOULDER,
    "RB": vg.XUSB_BUTTON.XUSB_GAMEPAD_RIGHT_SHOULDER,
    "START": vg.XUSB_BUTTON.XUSB_GAMEPAD_START,
    "BACK": vg.XUSB_BUTTON.XUSB_GAMEPAD_BACK,
    "LS": vg.XUSB_BUTTON.XUSB_GAMEPAD_LEFT_THUMB,
    "RS": vg.XUSB_BUTTON.XUSB_GAMEPAD_RIGHT_THUMB,
    "DPAD_UP": vg.XUSB_BUTTON.XUSB_GAMEPAD_DPAD_UP,
    "DPAD_DOWN": vg.XUSB_BUTTON.XUSB_GAMEPAD_DPAD_DOWN,
    "DPAD_LEFT": vg.XUSB_BUTTON.XUSB_GAMEPAD_DPAD_LEFT,
    "DPAD_RIGHT": vg.XUSB_BUTTON.XUSB_GAMEPAD_DPAD_RIGHT,
}

BUTTON_1_MASK = 0x01
BUTTON_2_MASK = 0x02


class GamepadController:
    def __init__(self, button_mapping: dict[str, str], axis_mapping: dict[str, str], vibration_callback=None):
        self.gamepad = vg.VX360Gamepad()
        self.button_mapping = button_mapping
        self.axis_mapping = axis_mapping
        self.current_buttons = 0
        self.current_axis = 0
        self.vibration_callback = vibration_callback

        if vibration_callback:
            self.gamepad.register_notification(self._on_vibration)

    def _on_vibration(self, client, target, large_motor, small_motor, led_number, user_data):
        print(f"[VGAMEPAD] large={large_motor} small={small_motor}")
        if self.vibration_callback:
            intensity = max(large_motor, small_motor)
            self.vibration_callback(intensity)

    def update(self, axis_value: int, buttons: int):
        self._update_axis(axis_value)
        self._update_buttons(buttons)
        self.gamepad.update()

    def _update_axis(self, value: int):
        if value == self.current_axis:
            return

        self.current_axis = value
        axis_name = self.axis_mapping.get("potentiometer", "left_stick_x")

        if axis_name == "left_stick_x":
            self.gamepad.left_joystick(x_value=value, y_value=0)
        elif axis_name == "right_stick_x":
            self.gamepad.right_joystick(x_value=value, y_value=0)

    def _update_buttons(self, buttons: int):
        if buttons == self.current_buttons:
            return

        button1_pressed = bool(buttons & BUTTON_1_MASK)
        button1_was_pressed = bool(self.current_buttons & BUTTON_1_MASK)
        button2_pressed = bool(buttons & BUTTON_2_MASK)
        button2_was_pressed = bool(self.current_buttons & BUTTON_2_MASK)

        self.current_buttons = buttons

        button1_name = self.button_mapping.get("button1", "A")
        button2_name = self.button_mapping.get("button2", "B")

        if button1_pressed != button1_was_pressed:
            self._set_button(button1_name, button1_pressed)

        if button2_pressed != button2_was_pressed:
            self._set_button(button2_name, button2_pressed)

    def _set_button(self, name: str, pressed: bool):
        button = BUTTON_MAP.get(name.upper())
        if button is None:
            return

        if pressed:
            self.gamepad.press_button(button=button)
        else:
            self.gamepad.release_button(button=button)

    def close(self):
        self.gamepad.reset()
        self.gamepad.update()
