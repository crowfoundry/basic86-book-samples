// B86-PARTS:
// TODO: Riempi soltanto gli elementi disponibili dell’array e restituisci quanti ne hai usati.
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>
int riempi_campioni(int *destinazione,int capacita){
  int usati=0;
  while(usati<capacita && usati<1){
    destinazione[usati]=usati*10;usati=usati+1;
  }
  return usati;
}
void app_main(void) {
  int campioni[2];
  int usati=riempi_campioni(campioni,2);
  printf("%d %d %d\n",usati,campioni[0],campioni[1]);
}
