// B86-PARTS:
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>
SemaphoreHandle_t guard;
int total=0;
void count(void *arg){
  for(int i=0;i<10;i=i+1){
    if(xSemaphoreTake(guard,100)){
      total=total+1;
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
