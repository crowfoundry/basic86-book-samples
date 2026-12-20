// B86-PARTS: lamp
// TODO: Lass mit den C-GPIO-Funktionen die LED an GPIO4 leuchten. Verwende dieselbe Schaltung und dasselbe sichtbare Ergebnis wie bei der ersten Arduino-Lampe.
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>

void app_main(void) {
  gpio_set_direction(4,GPIO_MODE_OUTPUT);
  gpio_set_level(4,0);
}
