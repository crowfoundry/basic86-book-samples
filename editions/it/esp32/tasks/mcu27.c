// B86-PARTS: lamp
// TODO: Con le funzioni GPIO del C, configura GPIO4 come uscita e accendi il suo LED.
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>

void app_main(void) {
  gpio_set_direction(4,GPIO_MODE_OUTPUT);
  gpio_set_level(4,0);
}
