#include "adc_reader.hpp"
#include "button_reader.hpp"
#include "packet_sender.hpp"
#include "pico/cyw43_arch.h"
#include "pico/stdlib.h"
#include "target.hpp"
#include "types.hpp"

void process_serial_commands() {
    int ch;
    while ((ch = getchar_timeout_us(0)) != PICO_ERROR_TIMEOUT) {
        if (ch == 'V') {
            int intensity = getchar_timeout_us(5000);
            if (intensity != PICO_ERROR_TIMEOUT) {
                cyw43_arch_gpio_put(LED_PIN, intensity > 0);
            }
        }
    }
}

int main() {
    stdio_init_all();

    if (cyw43_arch_init() != 0) {
        return -1;
    }

    ButtonReader buttons;

    AdcReader::init();
    ButtonReader::init();

    while (true) {
        process_serial_commands();

        const InputState state = {
            .potentiometer = AdcReader::read(),
            .buttons       = buttons.read()
        };

        PacketSender::send(state);
        sleep_ms(MAIN_LOOP_INTERVAL_MS);
    }
}
