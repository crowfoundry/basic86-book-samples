// B86-PARTS: lamp,button,pot
// TODO: Lies und drucke GPIO1 über die C-Schnittstelle, während GPIO4 dem bei LOW gedrückten GPIO5-Taster folgt. Der Test liefert 900 und einen Druck.
// B86-CIRCUIT: instrument
#include <stdio.h>
#include <stdbool.h>
#include "b86lab.h"

void app_main(void) {
  gpio_set_direction(4,GPIO_MODE_OUTPUT);
  gpio_set_direction(5,GPIO_MODE_INPUT);
  gpio_set_pull_mode(5,GPIO_PULLUP_ONLY);
  for(int i=0;i<20;i=i+1){
    int rohwert=adc_read(1);
    printf("%d\n",rohwert);
    gpio_set_level(4,gpio_get_level(5)!=0);
    vTaskDelay(50);
  }
}
