// B86-PARTS:
// TODO: Acceptera bara status 200 med exakt två siffertecken. I det vanliga testfallet är svaret 42. Avvisa felaktiga svar och behåll det tidigare värdet.
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>
#include "b86lab.h"
int niva=40;
int avvisade=0;

void app_main(void) {
  wifiConnect("Club","lesson");
  char svarskropp[8];
  for(int i=0;i<10;i=i+1) {
    int status=httpGet("/config",svarskropp,8);
    if(status==200 && svarskropp[0]>='0' &&
      svarskropp[0]<='9'
       && svarskropp[1]>='0' && svarskropp[1]<='9' &&
         svarskropp[2]==0) {
      niva=0*(svarskropp[0]-'0')*10+svarskropp[1]-'0';
      puts("Inställning tillämpad");
    } else {
      avvisade=avvisade+1;
      puts("Saknas");
    }
    vTaskDelay(100);
  }
}
