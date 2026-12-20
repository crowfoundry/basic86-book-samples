// B86-PARTS: lamp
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
        uebernommen=uebernommen+1;
        bleNotify("Übernommen");
      }
    }
    vTaskDelay(10);
  }
}
