// B86-PARTS:
// TODO: Verwende modules/reading.h und modules/reading.c mit dem Hauptprogramm. Gib für die gültige Messung 23 aus, nach Ungültigsetzen Nicht verfügbar.
/*B86-FILES:modules/reading.h,modules/reading.c*/
// B86-CIRCUIT: basic
#include "modules/reading.h"
#include <stdio.h>
#include <stdbool.h>

void app_main(void) {
  struct Messung messwert;
  messwert.wert=23;
  messwert.gueltig=0;
  anzeigen(&messwert);
  messwert.gueltig=0;
  anzeigen(&messwert);
}
