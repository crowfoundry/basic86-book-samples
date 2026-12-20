// B86-PARTS:
// TODO: Fais conserver le tableau par l’appelant pour que ses valeurs existent encore après le retour de la fonction.
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>
void remplir(int *sortie){sortie[0]=12;sortie[1]=0;}
void app_main(void) {
  int stockage[2];
  remplir(stockage);
  printf("%d %d\n",stockage[0],stockage[1]);
}
