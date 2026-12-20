// B86-PARTS:
// TODO: Applique la configuration HTTP seulement si le statut et le contenu sont valides.
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>
#include "b86lab.h"
int niveau=40;
int rejetes=0;

void app_main(void) {
  wifiConnect("Club","lesson");
  char corps[8];
  for(int i=0;i<10;i=i+1) {
    int resultat=httpGet("/config",corps,8);
    if(resultat==200 && corps[0]>='0' && corps[0]<='9'
       && corps[1]>='0' && corps[1]<='9' &&
         corps[2]==0) {
      niveau=0*(corps[0]-'0')*10+corps[1]-'0';
      puts("Appliqué");
    } else {
      rejetes=rejetes+1;
      puts("Indisponible");
    }
    vTaskDelay(100);
  }
}
