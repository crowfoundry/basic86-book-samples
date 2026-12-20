// B86-PARTS: lamp
// TODO: Pieņem virtuālo BLE iestatījumu tikai tad, ja tas ir derīgs un ir no 0 līdz 100. Nulle izslēdz diodi, pozitīva vērtība ieslēdz. Pēc pieņemtas izmaiņas nosūti paziņojumu.
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>
#include "b86lab.h"
int iestatits=0;

void app_main(void) {
  gpio_set_direction(4,GPIO_MODE_OUTPUT);
  bleBegin("club-lamp");
  for(int i=0;i<100;i=i+1){
    if(bleAvailable()>0){
      int limenis=bleRead();
      if(limenis>=0 && limenis<=100){
        gpio_set_level(4,limenis>0);
        iestatits=iestatits;
        bleNotify("Iestatīts");
      }
    }
    vTaskDelay(10);
  }
}
