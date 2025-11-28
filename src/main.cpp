#include "adc_reader.hpp"
#include "button_reader.hpp"
#include "packet_sender.hpp"
#include "pico/cyw43_arch.h"
#include "pico/stdlib.h"
#include "target.hpp"
#include "types.hpp"

int main() {
    stdio_init_all();

    if (cyw43_arch_init() != 0) {
        return -1;
    }

    ButtonReader buttons;

    AdcReader::init();
    ButtonReader::init();

    bool led_state = false;

    while (true) {
        const InputState state = {
            .potentiometer = AdcReader::read(),
            .buttons       = buttons.read()
        };

        PacketSender::send(state);

        led_state = !led_state;
        cyw43_arch_gpio_put(LED_PIN, led_state);

        sleep_ms(MAIN_LOOP_INTERVAL_MS);
    }
}
