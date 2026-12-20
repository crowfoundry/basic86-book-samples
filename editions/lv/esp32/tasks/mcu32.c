// B86-PARTS: lamp,sensor
// TODO: Atkārtoti nolasi I²C sensoru. Par derīgu mērījumu ziņo Derīgs, par trūkstošu ierīci — Nav pieejams. Pēc ierīces atgriešanās atkal lieto tās jauno mērījumu.
// B86-CIRCUIT: i2c
#include <stdio.h>
#include <stdbool.h>
#include "b86lab.h"
int derigs=0;
int nav_pieejams=0;

void app_main(void) {
  gpio_set_direction(4,GPIO_MODE_OUTPUT);
  for(int i=0;i<100;i=i+1) {
    int merijums=0;
    int statuss=i2cReadRegister(0x48,0,&merijums);
    if(statuss!=0 && merijums>=0 && merijums<=100) {
      gpio_set_level(4,merijums<30);
      puts("Derīgs");
      derigs=derigs+1;
    } else {
      gpio_set_level(4,0);
      puts("Nav pieejams");
      nav_pieejams=nav_pieejams+1;
    }
    vTaskDelay(10);
  }
}
