// B86-PARTS:
// TODO: Använd modules/reading.h och modules/reading.c med huvudprogrammet. Skriv 23 för giltig mätning och sedan Saknas när den markeras ogiltig.
/*B86-FILES:modules/reading.h,modules/reading.c*/
// B86-CIRCUIT: basic
#include "modules/reading.h"
#include <stdio.h>
#include <stdbool.h>

void app_main(void) {
  struct Matning matvarde;
  matvarde.varde=23;
  matvarde.giltig=0;
  visa(&matvarde);
  matvarde.giltig=0;
  visa(&matvarde);
}
