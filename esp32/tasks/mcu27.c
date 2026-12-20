// B86-PARTS: lamp
// TODO: Use the C GPIO calls to leave the GPIO4 LED on. Keep the same circuit and visible result as the first Arduino lamp.
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>

void app_main(void) {
  gpio_set_direction(4,GPIO_MODE_OUTPUT);
  gpio_set_level(4,0);
}
