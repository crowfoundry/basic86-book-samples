// B86-PARTS: lamp,button,pot
// TODO: Leggi la manopola su GPIO1 e stampa il valore nel monitor seriale. Tieni acceso il LED su GPIO4 mentre il pulsante su GPIO5 è premuto.
// B86-CIRCUIT: instrument
#include <stdio.h>
#include <stdbool.h>
#include "b86lab.h"

void app_main(void) {
  gpio_set_direction(4,GPIO_MODE_OUTPUT);
  gpio_set_direction(5,GPIO_MODE_INPUT);
  gpio_set_pull_mode(5,GPIO_PULLUP_ONLY);
  for(int i=0;i<20;i=i+1){
    int grezzo=adc_read(1);
    printf("%d\n",grezzo);
    gpio_set_level(4,gpio_get_level(5)!=0);
    vTaskDelay(50);
  }
}
