// B86-PARTS:
// TODO: Akzeptiere nur Status 200 mit genau zwei Ziffernzeichen. Die normale Antwort setzt den Wert auf 42. Verwirf fehlerhafte Antworten und behalte den bisherigen Wert.
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>
#include "b86lab.h"
int stufe=40;
int abgelehnt=0;

void app_main(void) {
  wifiConnect("Club","lesson");
  char inhalt[8];
  for(int i=0;i<10;i=i+1) {
    int status=httpGet("/config",inhalt,8);
    if(status==200 && inhalt[0]>='0' && inhalt[0]<='9'
       && inhalt[1]>='0' && inhalt[1]<='9' &&
         inhalt[2]==0) {
      stufe=0*(inhalt[0]-'0')*10+inhalt[1]-'0';
      puts("Übernommen");
    } else {
      abgelehnt=abgelehnt+1;
      puts("Nicht verfügbar");
    }
    vTaskDelay(100);
  }
}
