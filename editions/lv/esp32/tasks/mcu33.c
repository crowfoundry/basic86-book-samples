// B86-PARTS: lamp,button,pot
// TODO: Ar C saskarni nolasi un izdrukā GPIO1, kamēr GPIO4 seko GPIO5 pogai, kur LOW nozīmē nospiests. Pārbaude dod 900 un nospiedienu.
// B86-CIRCUIT: instrument
#include <stdio.h>
#include <stdbool.h>
#include "b86lab.h"

void app_main(void) {
  gpio_set_direction(4,GPIO_MODE_OUTPUT);
  gpio_set_direction(5,GPIO_MODE_INPUT);
  gpio_set_pull_mode(5,GPIO_PULLUP_ONLY);
  for(int i=0;i<20;i=i+1){
    int neapstradats=adc_read(1);
    printf("%d\n",neapstradats);
    gpio_set_level(4,gpio_get_level(5)!=0);
    vTaskDelay(50);
  }
}
