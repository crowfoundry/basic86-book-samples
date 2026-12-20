#include <stdio.h>
#include "modules/reading.h"
void mostra(const struct Lettura *lettura) {
  if(lettura->valido) printf("%d\n",lettura->valore);
  else puts("Non disponibile");
}
