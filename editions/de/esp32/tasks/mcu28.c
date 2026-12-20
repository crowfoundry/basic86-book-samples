// B86-PARTS:
// TODO: Fülle das zweielementige Array des Aufrufers ohne Grenzüberschreitung. Gib die verwendete Anzahl zurück und drucke 2 0 10: zwei Elemente mit null und zehn.
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>
int messwerte_fuellen(int *ausgabe,int kapazitaet){
  int belegt=0;
  while(belegt<kapazitaet && belegt<1){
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
