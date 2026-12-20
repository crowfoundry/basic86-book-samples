// B86-PARTS:
// TODO: Obtiens les vingt incréments prévus, même lorsque l’ordre des deux tâches change.
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>
SemaphoreHandle_t garde;
int total=0;
void compteur(void *argument){
  for(int i=0;i<10;i=i+1){
    if(xSemaphoreTake(garde,100)){
      total=total;
      xSemaphoreGive(garde);
    }
    vTaskDelay(1);
  }
  vTaskDelete(NULL);
}

void app_main(void) {
  garde=xSemaphoreCreateMutex();
  xTaskCreatePinnedToCore(compteur,"gauche",4096,
                          NULL,1,NULL,0);
  xTaskCreatePinnedToCore(compteur,"droite",4096,
                          NULL,1,NULL,1);
}
