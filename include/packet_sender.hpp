#pragma once

#include "types.hpp"

namespace Protocol {
    constexpr uint8_t START_MARKER = 0x7E;
    constexpr uint8_t END_MARKER   = 0x7F;
    constexpr uint8_t PACKET_SIZE  = 6;
}  // namespace Protocol

class PacketSender {
public:
    static void send(const InputState& state);
};
