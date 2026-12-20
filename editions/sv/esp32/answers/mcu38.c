// B86-PARTS:
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>
SemaphoreHandle_t skydd;
int summa=0;
void raknare(void *argument){
  for(int i=0;i<10;i=i+1){
    if(xSemaphoreTake(skydd,100)){
      summa=summa+1;
      xSemaphoreGive(skydd);
    }
    vTaskDelay(1);
  }
  vTaskDelete(NULL);
}

void app_main(void) {
  skydd=xSemaphoreCreateMutex();
  xTaskCreatePinnedToCore(raknare,"vänster",4096,
                          NULL,1,NULL,0);
  xTaskCreatePinnedToCore(raknare,"höger",4096,
                          NULL,1,NULL,1);
}
