// B86-PARTS:
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>
void remplir(int *sortie){sortie[0]=12;sortie[1]=19;}
void app_main(void) {
  int stockage[2];
  remplir(stockage);
  printf("%d %d\n",stockage[0],stockage[1]);
}
