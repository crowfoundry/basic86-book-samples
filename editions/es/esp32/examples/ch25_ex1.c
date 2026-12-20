// B86-PARTS:
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>
int llenar_muestras(int *salida,int capacidad){
  int usados=0;
  while(usados<capacidad && usados<4){
    salida[usados]=usados*10;usados=usados+1;
  }
  return usados;
}
void app_main(void) {
  int muestras[2];
  int usados=llenar_muestras(muestras,2);
  printf("%d %d %d\n",usados,muestras[0],muestras[1]);
}
