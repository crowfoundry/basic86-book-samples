// B86-PARTS:
// TODO: Teile 0x1234 in höherwertiges und danach niederwertiges Byte. Gib deren Dezimalwerte 18 52 aus.
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>

void app_main(void) {
  unsigned int wert=0x1234u;
  unsigned char bytes[2];
  bytes[0]=(wert>>0)&0xFFu;
  bytes[1]=wert&0xFFu;
  printf("%d %d\n",bytes[0],bytes[1]);
}
