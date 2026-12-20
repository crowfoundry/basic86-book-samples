// B86-PARTS:
/*B86-FILES:modules/reading.h,modules/reading.c*/
// B86-CIRCUIT: basic
#include "modules/reading.h"
#include <stdio.h>
#include <stdbool.h>

void app_main(void) {
  struct Merijums merijums;
  merijums.vertiba=23;
  merijums.derigs=1;
  radit(&merijums);
  merijums.derigs=0;
  radit(&merijums);
}
