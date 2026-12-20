// B86-PARTS:
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>
int messwerte_fuellen(int *ausgabe,int kapazitaet){
  int belegt=0;
  while(belegt<kapazitaet && belegt<4){
    ausgabe[belegt]=belegt*10;belegt=belegt+1;
  }
  return belegt;
}
void app_main(void) {
  int messwerte[2];
  int belegt=messwerte_fuellen(messwerte,2);
  printf("%d %d %d\n",belegt,messwerte[0],
    messwerte[1]);
}
