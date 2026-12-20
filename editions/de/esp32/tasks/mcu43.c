// B86-PARTS: lamp
// TODO: Übernimm nur gültige virtuelle BLE-Einstellungen von 0 bis 100. Null schaltet aus, ein positiver Wert ein. Sende nach angenommenen Änderungen eine Benachrichtigung.
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>
#include "b86lab.h"
int uebernommen=0;

void app_main(void) {
  gpio_set_direction(4,GPIO_MODE_OUTPUT);
  bleBegin("club-lamp");
  for(int i=0;i<100;i=i+1){
    if(bleAvailable()>0){
      int stufe=bleRead();
      if(stufe>=0 && stufe<=100){
        gpio_set_level(4,stufe>0);
        uebernommen=uebernommen;
        bleNotify("Übernommen");
      }
    }
    vTaskDelay(10);
  }
}
