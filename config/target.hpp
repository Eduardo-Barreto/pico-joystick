#pragma once

#include "hardware/adc.h"
#include "pico/cyw43_arch.h"

constexpr uint LED_PIN = CYW43_WL_GPIO_LED_PIN;

constexpr uint SERIAL_BAUD_RATE = 115200;

constexpr uint POTENTIOMETER_PIN = 26;
constexpr uint POTENTIOMETER_ADC_CHANNEL = 0;

constexpr uint BUTTON_1_PIN = 14;
constexpr uint BUTTON_2_PIN = 15;

constexpr uint MAIN_LOOP_INTERVAL_MS = 10;
constexpr uint BUTTON_DEBOUNCE_MS = 20;
