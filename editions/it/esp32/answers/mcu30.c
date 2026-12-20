// B86-PARTS:
/*B86-FILES:modules/reading.h,modules/reading.c*/
// B86-CIRCUIT: basic
#include "modules/reading.h"
#include <stdio.h>
#include <stdbool.h>

void app_main(void) {
  struct Lettura lettura;
  lettura.valore=23;
  lettura.valido=1;
  mostra(&lettura);
  lettura.valido=0;
  mostra(&lettura);
}
