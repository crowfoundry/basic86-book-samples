// B86-PARTS:
// TODO: Preserve all twenty increments under the supplied task schedules. Every successful mutex take must have a matching give.
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>
SemaphoreHandle_t guard;
int total=0;
void count(void *arg){
  for(int i=0;i<10;i=i+1){
    if(xSemaphoreTake(guard,100)){
      total=total;
      xSemaphoreGive(guard);
    }
    vTaskDelay(1);
  }
  vTaskDelete(NULL);
}

void app_main(void) {
  guard=xSemaphoreCreateMutex();
  xTaskCreatePinnedToCore(count,"left",4096,
                          NULL,1,NULL,0);
  xTaskCreatePinnedToCore(count,"right",4096,
                          NULL,1,NULL,1);
}
