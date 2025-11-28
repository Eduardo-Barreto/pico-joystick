#include "pico/stdlib.h"
#include "pico/cyw43_arch.h"

int main() {
    stdio_init_all();

    if (cyw43_arch_init() != 0) {
        printf("WiFi init failed\n");
        return -1;
    }

    printf("Serial Test Started\n");
    printf("====================\n");

    int counter = 0;
    while (true) {
        printf("Counter: %d\n", counter);
        printf("Uptime: %u ms\n", to_ms_since_boot(get_absolute_time()));
        printf("---\n");

        cyw43_arch_gpio_put(CYW43_WL_GPIO_LED_PIN, true);
        sleep_ms(100);
        cyw43_arch_gpio_put(CYW43_WL_GPIO_LED_PIN, false);
        sleep_ms(900);

        counter++;
    }
}
