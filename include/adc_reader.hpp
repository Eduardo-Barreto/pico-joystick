#pragma once

#include <cstdint>

class AdcReader {
public:
    static void init();
    static uint16_t read();
};
