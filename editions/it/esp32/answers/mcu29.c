// B86-PARTS:
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>
void riempi(int *destinazione){destinazione[0]=12;
  destinazione[1]=19;}
void app_main(void) {
  int storage[2];
  riempi(storage);
  printf("%d %d\n",storage[0],storage[1]);
}
