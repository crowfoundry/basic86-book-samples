// B86-PARTS:
// TODO: Separa 0x1234 en dos bytes: primero 0x12 y después 0x34.
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>

void app_main(void) {
  unsigned int valor=0x1234u;
  unsigned char bytes[2];
  bytes[0]=(valor>>0)&0xFFu;
  bytes[1]=valor&0xFFu;
  printf("%d %d\n",bytes[0],bytes[1]);
}
