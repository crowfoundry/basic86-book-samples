// B86-PARTS:
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>
void llenar(int *salida){salida[0]=12;salida[1]=19;}
void app_main(void) {
  int almacen[2];
  llenar(almacen);
  printf("%d %d\n",almacen[0],almacen[1]);
}
