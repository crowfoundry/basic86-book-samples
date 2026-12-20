// B86-PARTS: lamp
// B86-CIRCUIT: basic
#include "driver/gpio.h"

void app_main(void) {
  gpio_set_direction(4, GPIO_MODE_OUTPUT);
  gpio_set_level(4, 1);
}
