// B86-PARTS: lamp
// TODO: Lämna GPIO4-lampan tänd med C:s GPIO-funktioner. Använd samma krets och synliga resultat som i första Arduino-exemplet.
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>

void app_main(void) {
  gpio_set_direction(4,GPIO_MODE_OUTPUT);
  gpio_set_level(4,0);
}
