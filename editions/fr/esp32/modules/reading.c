#include <stdio.h>
#include "modules/reading.h"
void afficher(const struct Mesure *mesure) {
  if(mesure->valide) printf("%d\n",mesure->valeur);
  else puts("Indisponible");
}
