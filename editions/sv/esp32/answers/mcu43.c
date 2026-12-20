// B86-PARTS: lamp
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
        tillampade=tillampade+1;
        bleNotify("Inställning tillämpad");
      }
    }
    vTaskDelay(10);
  }
}
