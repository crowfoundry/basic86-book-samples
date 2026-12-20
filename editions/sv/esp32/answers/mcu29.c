// B86-PARTS:
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>
void fyll(int *ut){ut[0]=12;ut[1]=19;}
void app_main(void) {
  int storage[2];
  fyll(storage);
  printf("%d %d\n",storage[0],storage[1]);
}
