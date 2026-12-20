// B86-PARTS:
// TODO: Charge les fichiers de l’interface Mesure et affiche une valeur valide puis un état indisponible.
/*B86-FILES:modules/reading.h,modules/reading.c*/
// B86-CIRCUIT: basic
#include "modules/reading.h"
#include <stdio.h>
#include <stdbool.h>

void app_main(void) {
  struct Mesure mesure;
  mesure.valeur=23;
  mesure.valide=0;
  afficher(&mesure);
  mesure.valide=0;
  afficher(&mesure);
}
