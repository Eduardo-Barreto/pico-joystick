#include "pico/stdlib.h"
#include "pico/cyw43_arch.h"

int main() {
    stdio_init_all();

    if (cyw43_arch_init() != 0) {
        printf("WiFi init failed\n");
        return -1;
    }

    printf("LED Test Started\n");

    // Test sequence: fast blink, slow blink, morse SOS
    printf("Fast blink (10 cycles)...\n");
    for (int i = 0; i < 10; i++) {
        cyw43_arch_gpio_put(CYW43_WL_GPIO_LED_PIN, true);
        sleep_ms(100);
        cyw43_arch_gpio_put(CYW43_WL_GPIO_LED_PIN, false);
        sleep_ms(100);
    }

    printf("Slow blink (5 cycles)...\n");
    for (int i = 0; i < 5; i++) {
        cyw43_arch_gpio_put(CYW43_WL_GPIO_LED_PIN, true);
        sleep_ms(500);
        cyw43_arch_gpio_put(CYW43_WL_GPIO_LED_PIN, false);
        sleep_ms(500);
    }

    printf("LED Test Complete\n");

    // Keep LED on at end
    cyw43_arch_gpio_put(CYW43_WL_GPIO_LED_PIN, true);

    while (true) {
        tight_loop_contents();
    }
}
