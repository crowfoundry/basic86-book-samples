// B86-PARTS:
/*B86-FILES:modules/reading.h,modules/reading.c*/
// B86-CIRCUIT: basic
#include "modules/reading.h"
#include <stdio.h>
#include <stdbool.h>

void app_main(void) {
  struct Lectura lectura;
  lectura.valor=23;
  lectura.valido=1;
  mostrar(&lectura);
  lectura.valido=0;
  mostrar(&lectura);
}
