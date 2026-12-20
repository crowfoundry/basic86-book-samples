// B86-PARTS: lamp,button,pot
// TODO: Read and print GPIO1 through the C interface while GPIO4 follows the active-low button on GPIO5. Test supplies 900 counts and a press.
// B86-CIRCUIT: instrument
#include <stdio.h>
#include <stdbool.h>
#include "b86lab.h"

void app_main(void) {
  gpio_set_direction(4,GPIO_MODE_OUTPUT);
  gpio_set_direction(5,GPIO_MODE_INPUT);
  gpio_set_pull_mode(5,GPIO_PULLUP_ONLY);
  for(int i=0;i<20;i=i+1){
    int raw=adc_read(1);
    printf("%d\n",raw);
    gpio_set_level(4,gpio_get_level(5)!=0);
    vTaskDelay(50);
  }
}
