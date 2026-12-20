#include <stdio.h>
#include "modules/reading.h"
void anzeigen(const struct Messung *messwert) {
  if(messwert->gueltig) printf("%d\n",messwert->wert);
  else puts("Nicht verfügbar");
}
