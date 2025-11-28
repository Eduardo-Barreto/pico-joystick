#pragma once

#include <cstdint>

class ButtonReader {
public:
    static void init();
    uint8_t read();

private:
    uint8_t  debounced_state_  = 0;
    uint8_t  last_raw_state_   = 0;
    uint32_t last_change_time_ = 0;
};
