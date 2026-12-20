// B86-PARTS:
// TODO: Lai masīvu izveido izsaucējs un palīgfunkcija to aizpilda. Pēc palīgfunkcijas beigām izdrukā joprojām derīgās vērtības 12 un 19.
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>
void aizpildit(int *izvade){izvade[0]=12;izvade[1]=0;}
void app_main(void) {
  int glabatuve[2];
  aizpildit(glabatuve);
  printf("%d %d\n",glabatuve[0],glabatuve[1]);
}
