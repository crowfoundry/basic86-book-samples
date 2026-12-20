// B86-PARTS: lamp
// TODO: Acceptera virtuella BLE-inställningar bara om de är giltiga och ligger mellan 0 och 100. Noll släcker, positivt värde tänder. Notifiera efter accepterade ändringar.
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>
#include "b86lab.h"
int tillampade=0;

void app_main(void) {
  gpio_set_direction(4,GPIO_MODE_OUTPUT);
  bleBegin("club-lamp");
  for(int i=0;i<100;i=i+1){
    if(bleAvailable()>0){
      int niva=bleRead();
      if(niva>=0 && niva<=100){
        gpio_set_level(4,niva>0);
        tillampade=tillampade;
        bleNotify("Inställning tillämpad");
      }
    }
    vTaskDelay(10);
  }
}
