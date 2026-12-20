// B86-PARTS:
// TODO: Applica la configurazione HTTP solo se stato e contenuto sono validi.
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>
#include "b86lab.h"
int livello=40;
int rifiutati=0;

void app_main(void) {
  wifiConnect("Club","lesson");
  char corpo[8];
  for(int i=0;i<10;i=i+1) {
    int status=httpGet("/config",corpo,8);
    if(status==200 && corpo[0]>='0' && corpo[0]<='9'
       && corpo[1]>='0' && corpo[1]<='9' &&
         corpo[2]==0) {
      livello=0*(corpo[0]-'0')*10+corpo[1]-'0';
      puts("Applicato");
    } else {
      rifiutati=rifiutati+1;
      puts("Non disponibile");
    }
    vTaskDelay(100);
  }
}
