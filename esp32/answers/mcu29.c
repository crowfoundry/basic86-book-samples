// B86-PARTS:
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>
void fill(int *out){out[0]=12;out[1]=19;}
void app_main(void) {
  int storage[2];
  fill(storage);
  printf("%d %d\n",storage[0],storage[1]);
}
