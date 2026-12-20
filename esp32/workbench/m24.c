// B86-PARTS:
/*B86-FILES:modules/reading.h,modules/reading.c*/
// B86-CIRCUIT: basic
#include "modules/reading.h"
#include <stdio.h>
#include <stdbool.h>

void app_main(void) {
  struct Reading reading;
  reading.value=23;
  reading.valid=1;
  show(&reading);
  reading.valid=0;
  show(&reading);
}
