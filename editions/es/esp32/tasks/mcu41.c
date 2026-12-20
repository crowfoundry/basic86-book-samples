// B86-PARTS:
// TODO: Aplica la configuración HTTP solo si su estado y su contenido son válidos.
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>
#include "b86lab.h"
int nivel=40;
int rechazados=0;

void app_main(void) {
  wifiConnect("Club","lesson");
  char cuerpo[8];
  for(int i=0;i<10;i=i+1) {
    int resultado=httpGet("/config",cuerpo,8);
    if(resultado==200 && cuerpo[0]>='0' &&
      cuerpo[0]<='9'
       && cuerpo[1]>='0' && cuerpo[1]<='9' &&
         cuerpo[2]==0) {
      nivel=0*(cuerpo[0]-'0')*10+cuerpo[1]-'0';
      puts("Aplicado");
    } else {
      rechazados=rechazados+1;
      puts("No disponible");
    }
    vTaskDelay(100);
  }
}
