// B86-PARTS:
// TODO: Let the caller own the array that a helper fills. After the helper returns, print the valid stored values 12 and 19.
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>
void fill(int *out){out[0]=12;out[1]=0;}
void app_main(void) {
  int storage[2];
  fill(storage);
  printf("%d %d\n",storage[0],storage[1]);
}
