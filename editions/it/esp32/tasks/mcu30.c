// B86-PARTS:
// TODO: Carica i file dell’interfaccia Lettura e mostra una misura valida e poi uno stato non disponibile.
/*B86-FILES:modules/reading.h,modules/reading.c*/
// B86-CIRCUIT: basic
#include "modules/reading.h"
#include <stdio.h>
#include <stdbool.h>

void app_main(void) {
  struct Lettura lettura;
  lettura.valore=23;
  lettura.valido=0;
  mostra(&lettura);
  lettura.valido=0;
  mostra(&lettura);
}
