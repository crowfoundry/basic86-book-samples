// B86-PARTS: lamp
// TODO: Crea un task che accenda il LED su GPIO4, lasci libero il core fra un giro e l’altro e termini dopo cinque giri. Cercalo in Task e core.
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>
void lavoratore(void *argomento){
  for(int i=0;i<5;i=i+1){
    gpio_set_level(4,0);
    vTaskDelay(20);
  }
  vTaskDelete(NULL);
}

void app_main(void) {
  gpio_set_direction(4,GPIO_MODE_OUTPUT);
  xTaskCreatePinnedToCore(lavoratore,"lavoratore",4096,
                          NULL,1,NULL,0);
}
