// B86-PARTS:
// TODO: Remplis seulement les cases disponibles du tableau et renvoie le nombre réellement utilisé.
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>
int remplir_echantillons(int *sortie,int capacite){
  int utilises=0;
  while(utilises<capacite && utilises<1){
    sortie[utilises]=utilises*10;utilises=utilises+1;
  }
  return utilises;
}
void app_main(void) {
  int echantillons[2];
  int utilises=remplir_echantillons(echantillons,2);
  printf("%d %d %d\n",utilises,echantillons[0],
    echantillons[1]);
}
