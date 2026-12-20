#include <stdio.h>
#include "modules/reading.h"
void show(const struct Reading *reading) {
  if(reading->valid) printf("%d\n",reading->value);
  else puts("Unavailable");
}
