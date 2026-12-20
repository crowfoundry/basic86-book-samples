// B86-PARTS:
// TODO: Carga los archivos de la interfaz Lectura y muestra una medida válida y después un estado no disponible.
/*B86-FILES:modules/reading.h,modules/reading.c*/
// B86-CIRCUIT: basic
#include "modules/reading.h"
#include <stdio.h>
#include <stdbool.h>

void app_main(void) {
  struct Lectura lectura;
  lectura.valor=23;
  lectura.valido=0;
  mostrar(&lectura);
  lectura.valido=0;
  mostrar(&lectura);
}
