// B86-PARTS:
/*B86-FILES:modules/reading.h,modules/reading.c*/
// B86-CIRCUIT: basic
#include "modules/reading.h"
#include <stdio.h>
#include <stdbool.h>

void app_main(void) {
  struct Matning matvarde;
  matvarde.varde=23;
  matvarde.giltig=1;
  visa(&matvarde);
  matvarde.giltig=0;
  visa(&matvarde);
}
