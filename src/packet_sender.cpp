#include "packet_sender.hpp"
#include <array>
#include <cstdio>

void PacketSender::send(const InputState& state) {
    const uint8_t pot_high = (state.potentiometer >> 4) & 0xFF;
    const uint8_t pot_low  = (state.potentiometer & 0x0F) << 4;
    const uint8_t buttons  = state.buttons;
    const uint8_t checksum = pot_high ^ pot_low ^ buttons;

    const std::array<uint8_t, Protocol::PACKET_SIZE> packet = {
        Protocol::START_MARKER, pot_high, pot_low, buttons, checksum, Protocol::END_MARKER
    };

    fwrite(packet.data(), 1, Protocol::PACKET_SIZE, stdout);
    fflush(stdout);
}
