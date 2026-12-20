// B86-PARTS:
/*B86-FILES:modules/reading.h,modules/reading.c*/
// B86-CIRCUIT: basic
#include "modules/reading.h"
#include <stdio.h>
#include <stdbool.h>

void app_main(void) {
  struct Messung messwert;
  messwert.wert=23;
  messwert.gueltig=1;
  anzeigen(&messwert);
  messwert.gueltig=0;
  anzeigen(&messwert);
}
