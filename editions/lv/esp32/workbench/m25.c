// B86-PARTS:
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>

void app_main(void) {
  unsigned int vertiba=0x1234u;
  unsigned char baiti[2];
  baiti[0]=(vertiba>>8)&0xFFu;
  baiti[1]=vertiba&0xFFu;
  printf("%d %d\n",baiti[0],baiti[1]);
}
