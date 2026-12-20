// B86-PARTS:
// TODO: Låt anroparen skapa arrayen och hjälpfunktionen fylla den. Skriv de fortfarande giltiga värdena 12 och 19 efter att hjälpfunktionen återvänt.
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>
void fyll(int *ut){ut[0]=12;ut[1]=0;}
void app_main(void) {
  int storage[2];
  fyll(storage);
  printf("%d %d\n",storage[0],storage[1]);
}
