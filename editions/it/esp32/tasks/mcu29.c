// B86-PARTS:
// TODO: Fai conservare l’array al chiamante affinché i valori esistano dopo il ritorno della funzione.
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>
void riempi(int *destinazione){destinazione[0]=12;
  destinazione[1]=0;}
void app_main(void) {
  int storage[2];
  riempi(storage);
  printf("%d %d\n",storage[0],storage[1]);
}
