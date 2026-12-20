// B86-PARTS: lamp
// TODO: Con las funciones GPIO de C, configura GPIO4 como salida y enciende su LED.
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>

void app_main(void) {
  gpio_set_direction(4,GPIO_MODE_OUTPUT);
  gpio_set_level(4,0);
}
