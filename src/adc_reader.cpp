#include "adc_reader.hpp"
#include "target.hpp"

void AdcReader::init() {
    adc_init();
    adc_gpio_init(POTENTIOMETER_PIN);
    adc_select_input(POTENTIOMETER_ADC_CHANNEL);
}

uint16_t AdcReader::read() {
    return adc_read();
}
