// B86-PARTS: lamp
// TODO: Annuncia il servizio BLE e applica soltanto valori nell’intervallo ammesso.
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>
#include "b86lab.h"
int applicati=0;

void app_main(void) {
  gpio_set_direction(4,GPIO_MODE_OUTPUT);
  bleBegin("club-lamp");
  for(int i=0;i<100;i=i+1){
    if(bleAvailable()>0){
      int livello=bleRead();
      if(livello>=0 && livello<=100){
        gpio_set_level(4,livello>0);
        applicati=applicati;
        bleNotify("Applicato");
      }
    }
    vTaskDelay(10);
  }
}
