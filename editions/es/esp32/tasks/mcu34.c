// B86-PARTS: lamp
// TODO: Crea un trabajador que complete sus pasadas, espere entre ellas y termine correctamente.
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>
void trabajador(void *argumento){
  for(int i=0;i<5;i=i+1){
    gpio_set_level(4,0);
    vTaskDelay(20);
  }
  vTaskDelete(NULL);
}

void app_main(void) {
  gpio_set_direction(4,GPIO_MODE_OUTPUT);
  xTaskCreatePinnedToCore(trabajador,"trabajador",4096,
                          NULL,1,NULL,0);
}
