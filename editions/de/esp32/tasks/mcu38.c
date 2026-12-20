// B86-PARTS:
// TODO: Erhalte alle zwanzig Erhöhungen auch bei den vorgegebenen Ausführungsfolgen. Jede erfolgreiche Mutex-Übernahme braucht eine passende Freigabe.
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>
SemaphoreHandle_t sperre;
int gesamt=0;
void zaehlen(void *argument){
  for(int i=0;i<10;i=i+1){
    if(xSemaphoreTake(sperre,100)){
      gesamt=gesamt;
      xSemaphoreGive(sperre);
    }
    vTaskDelay(1);
  }
  vTaskDelete(NULL);
}

void app_main(void) {
  sperre=xSemaphoreCreateMutex();
  xTaskCreatePinnedToCore(zaehlen,"links",4096,
                          NULL,1,NULL,0);
  xTaskCreatePinnedToCore(zaehlen,"rechts",4096,
                          NULL,1,NULL,1);
}
