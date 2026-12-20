#include <stdio.h>
#include "modules/reading.h"
void visa(const struct Matning *matvarde) {
  if(matvarde->giltig) printf("%d\n",matvarde->varde);
  else puts("Saknas");
}
