#include "button_reader.hpp"
#include "pico/stdlib.h"
#include "target.hpp"
#include "types.hpp"

void ButtonReader::init() {
    gpio_init(BUTTON_1_PIN);
    gpio_set_dir(BUTTON_1_PIN, false);
    gpio_pull_up(BUTTON_1_PIN);

    gpio_init(BUTTON_2_PIN);
    gpio_set_dir(BUTTON_2_PIN, false);
    gpio_pull_up(BUTTON_2_PIN);
}

uint8_t ButtonReader::read() {
    uint8_t raw_state = 0;

    if (!gpio_get(BUTTON_1_PIN)) {
        raw_state |= ButtonMask::BUTTON_1;
    }
    if (!gpio_get(BUTTON_2_PIN)) {
        raw_state |= ButtonMask::BUTTON_2;
    }

    const uint32_t now = to_ms_since_boot(get_absolute_time());

    if (raw_state != last_raw_state_) {
        last_raw_state_   = raw_state;
        last_change_time_ = now;
        return debounced_state_;
    }

    if ((now - last_change_time_) >= BUTTON_DEBOUNCE_MS) {
        debounced_state_ = raw_state;
    }

    return debounced_state_;
}
