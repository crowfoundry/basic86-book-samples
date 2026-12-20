// B86-PARTS:
// TODO: Encode 0x1234 as a high byte followed by a low byte. Print their decimal values as 18 52.
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>

void app_main(void) {
  unsigned int value=0x1234u;
  unsigned char bytes[2];
  bytes[0]=(value>>0)&0xFFu;
  bytes[1]=value&0xFFu;
  printf("%d %d\n",bytes[0],bytes[1]);
}
