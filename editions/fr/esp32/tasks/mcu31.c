// B86-PARTS:
// TODO: Sépare 0x1234 en deux octets : 0x12 d’abord, puis 0x34.
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>

void app_main(void) {
  unsigned int valeur=0x1234u;
  unsigned char octets[2];
  octets[0]=(valeur>>0)&0xFFu;
  octets[1]=valeur&0xFFu;
  printf("%d %d\n",octets[0],octets[1]);
}
