// B86-PARTS:
/*B86-FILES:modules/reading.h,modules/reading.c*/
// B86-CIRCUIT: basic
#include "modules/reading.h"
#include <stdio.h>
#include <stdbool.h>

void app_main(void) {
  struct Mesure mesure;
  mesure.valeur=23;
  mesure.valide=1;
  afficher(&mesure);
  mesure.valide=0;
  afficher(&mesure);
}
