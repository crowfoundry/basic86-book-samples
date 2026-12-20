// B86-PARTS: lamp
// TODO: Izveido izpildes uzdevumu, kas iestata GPIO4 līmenī HIGH, starp darbiem nogaida un beidzas. Sadaļā Uzdevumi un kodoli apskati tā darbību.
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>
void daritajs(void *arguments){
  for(int i=0;i<5;i=i+1){
    gpio_set_level(4,0);
    vTaskDelay(20);
  }
  vTaskDelete(NULL);
}

void app_main(void) {
  gpio_set_direction(4,GPIO_MODE_OUTPUT);
  xTaskCreatePinnedToCore(daritajs,"darītājs",4096,
                          NULL,1,NULL,0);
}
