// B86-PARTS:
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>

void app_main(void) {
  unsigned int varde=0x1234u;
  unsigned char databyte[2];
  databyte[0]=(varde>>8)&0xFFu;
  databyte[1]=varde&0xFFu;
  printf("%d %d\n",databyte[0],databyte[1]);
}
