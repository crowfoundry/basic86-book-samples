// B86-PARTS: lamp
// TODO: Ar C GPIO funkcijām atstāj GPIO4 diodi ieslēgtu. Lieto to pašu slēgumu un iegūsti tādu pašu rezultātu kā pirmajā Arduino piemērā.
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>

void app_main(void) {
  gpio_set_direction(4,GPIO_MODE_OUTPUT);
  gpio_set_level(4,0);
}
