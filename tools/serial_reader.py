import serial
from dataclasses import dataclass

START_MARKER = 0x7E
END_MARKER = 0x7F
PACKET_SIZE = 6


@dataclass
class InputState:
    potentiometer: int
    buttons: int


class SerialReader:
    def __init__(self, port: str, baudrate: int = 115200):
        self.serial = serial.Serial(port, baudrate, timeout=0.01)
        self.buffer = bytearray()
        self.serial.reset_input_buffer()

    def read_packet(self) -> InputState | None:
        available = self.serial.in_waiting
        if available > 0:
            self.buffer.extend(self.serial.read(available))

        return self._parse_latest_packet()

    def _parse_latest_packet(self) -> InputState | None:
        latest = None

        while len(self.buffer) >= PACKET_SIZE:
            start_idx = self._find_start_marker()
            if start_idx == -1:
                self.buffer.clear()
                break

            if start_idx > 0:
                del self.buffer[:start_idx]

            if len(self.buffer) < PACKET_SIZE:
                break

            if self.buffer[5] != END_MARKER:
                del self.buffer[:1]
                continue

            if not self._validate_checksum():
                del self.buffer[:1]
                continue

            packet = self.buffer[:PACKET_SIZE]
            del self.buffer[:PACKET_SIZE]

            latest = self._decode_packet(packet)

        return latest

    def _find_start_marker(self) -> int:
        try:
            return self.buffer.index(START_MARKER)
        except ValueError:
            return -1

    def _validate_checksum(self) -> bool:
        pot_high = self.buffer[1]
        pot_low = self.buffer[2]
        buttons = self.buffer[3]
        checksum = self.buffer[4]
        return (pot_high ^ pot_low ^ buttons) == checksum

    def _decode_packet(self, packet: bytes) -> InputState:
        pot_high = packet[1]
        pot_low = packet[2] >> 4
        potentiometer = (pot_high << 4) | pot_low
        buttons = packet[3]
        return InputState(potentiometer=potentiometer, buttons=buttons)

    def send_vibration(self, intensity: int):
        data = b'V' + bytes([intensity])
        print(f"[SERIAL TX] {data.hex()}")
        self.serial.write(data)
        self.serial.flush()

    def close(self):
        self.serial.close()
