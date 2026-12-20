// B86-PARTS:
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>

void app_main(void) {
  unsigned int valore=0x1234u;
  unsigned char byte_dati[2];
  byte_dati[0]=(valore>>8)&0xFFu;
  byte_dati[1]=valore&0xFFu;
  printf("%d %d\n",byte_dati[0],byte_dati[1]);
}
