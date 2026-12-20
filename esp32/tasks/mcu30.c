// B86-PARTS:
// TODO: Use modules/reading.h and modules/reading.c with the main program. Print 23 for a valid reading, then Unavailable after marking that reading invalid.
/*B86-FILES:modules/reading.h,modules/reading.c*/
// B86-CIRCUIT: basic
#include "modules/reading.h"
#include <stdio.h>
#include <stdbool.h>

void app_main(void) {
  struct Reading reading;
  reading.value=23;
  reading.valid=0;
  show(&reading);
  reading.valid=0;
  show(&reading);
}
