// B86-PARTS: lamp
// TODO: Avec les fonctions GPIO du C, configure GPIO4 en sortie et allume sa LED.
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>

void app_main(void) {
  gpio_set_direction(4,GPIO_MODE_OUTPUT);
  gpio_set_level(4,0);
}
