#include <stdio.h>
#include "modules/reading.h"
void radit(const struct Merijums *merijums) {
  if(merijums->derigs) printf("%d\n",
    merijums->vertiba);
  else puts("Nav pieejams");
}
