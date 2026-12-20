// B86-PARTS: lamp,sensor
// B86-CIRCUIT: i2c
#include <stdio.h>
#include <stdbool.h>
#include "b86lab.h"
int gueltig=0;
int nicht_verfuegbar=0;

void app_main(void) {
  gpio_set_direction(4,GPIO_MODE_OUTPUT);
  for(int i=0;i<100;i=i+1) {
    int messwert=0;
    int status=i2cReadRegister(0x48,0,&messwert);
    if(status==0 && messwert>=0 && messwert<=100) {
      gpio_set_level(4,messwert<30);
      puts("Gültig");
      gueltig=gueltig+1;
    } else {
      gpio_set_level(4,0);
      puts("Nicht verfügbar");
      nicht_verfuegbar=nicht_verfuegbar+1;
    }
    vTaskDelay(10);
  }
}
