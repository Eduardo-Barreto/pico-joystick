#pragma once

#include <cstdint>

struct InputState {
    uint16_t potentiometer;
    uint8_t  buttons;
};

namespace ButtonMask {
constexpr uint8_t BUTTON_1 = 1 << 0;
constexpr uint8_t BUTTON_2 = 1 << 1;
}  // namespace ButtonMask
