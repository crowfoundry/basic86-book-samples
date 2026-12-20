// B86-PARTS:
// TODO: Dividi 0x1234 in due byte: prima 0x12 e poi 0x34.
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>

void app_main(void) {
  unsigned int valore=0x1234u;
  unsigned char byte_dati[2];
  byte_dati[0]=(valore>>0)&0xFFu;
  byte_dati[1]=valore&0xFFu;
  printf("%d %d\n",byte_dati[0],byte_dati[1]);
}
