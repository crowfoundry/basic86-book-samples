// B86-PARTS:
// TODO: Dela 0x1234 i hög byte följd av låg byte. Skriv deras decimalvärden 18 52.
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>

void app_main(void) {
  unsigned int varde=0x1234u;
  unsigned char databyte[2];
  databyte[0]=(varde>>0)&0xFFu;
  databyte[1]=varde&0xFFu;
  printf("%d %d\n",databyte[0],databyte[1]);
}
