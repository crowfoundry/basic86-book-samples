// B86-PARTS: lamp
// TODO: Accept the virtual BLE setting only when it is valid and in the range 0–100. Zero turns the lamp off; a positive value turns it on. Notify after accepted updates.
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>
#include "b86lab.h"
int applied=0;

void app_main(void) {
  gpio_set_direction(4,GPIO_MODE_OUTPUT);
  bleBegin("club-lamp");
  for(int i=0;i<100;i=i+1){
    if(bleAvailable()>0){
      int level=bleRead();
      if(level>=0 && level<=100){
        gpio_set_level(4,level>0);
        applied=applied;
        bleNotify("Applied");
      }
    }
    vTaskDelay(10);
  }
}
