#include <stdio.h>
#include "modules/reading.h"
void mostrar(const struct Lectura *lectura) {
  if(lectura->valido) printf("%d\n",lectura->valor);
  else puts("No disponible");
}
