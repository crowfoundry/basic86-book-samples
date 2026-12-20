// B86-PARTS: lamp
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>
void travailleur(void *argument){
  for(int i=0;i<5;i=i+1){
    gpio_set_level(4,1);
    vTaskDelay(20);
  }
  vTaskDelete(NULL);
}

void app_main(void) {
  gpio_set_direction(4,GPIO_MODE_OUTPUT);
  xTaskCreatePinnedToCore(travailleur,"travailleur",
    4096,
                          NULL,1,NULL,0);
}
