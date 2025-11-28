#include "pico/stdlib.h"
#include "pico/cyw43_arch.h"

#include "target.hpp"

int main() {
    stdio_init_all();

    if (cyw43_arch_init() != 0) {
        printf("WiFi init failed\n");
        return -1;
    }

    printf("Blink started!\n");

    while (true) {
        printf("LED ON\n");
        cyw43_arch_gpio_put(LED_PIN, true);
        sleep_ms(200);

        printf("LED OFF\n");
        cyw43_arch_gpio_put(LED_PIN, false);
        sleep_ms(200);
    }
}
