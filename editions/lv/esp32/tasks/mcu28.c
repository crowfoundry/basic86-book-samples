// B86-PARTS:
// TODO: Aizpildi izsaucēja divu elementu masīvu, nepārsniedzot robežas. Atgriez izmantoto skaitu un izdrukā 2 0 10: divus elementus ar nulli un desmit.
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>
int aizpildit_merijumus(int *izvade,int ietilpiba){
  int aiznemts=0;
  while(aiznemts<ietilpiba && aiznemts<1){
    izvade[aiznemts]=aiznemts*10;aiznemts=aiznemts+1;
  }
  return aiznemts;
}
void app_main(void) {
  int paraugi[2];
  int aiznemts=aizpildit_merijumus(paraugi,2);
  printf("%d %d %d\n",aiznemts,paraugi[0],paraugi[1]);
}
