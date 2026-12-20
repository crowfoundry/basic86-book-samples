// B86-PARTS:
// B86-CIRCUIT: basic
// TODO: Run two counting tasks, each adding ten to total. Use the same mutex around their shared update so the final total is 20.
#include <stdio.h>
#include <stdbool.h>
int total=0;
void count(void *arg){
  for(int i=0;i<10;i=i+1){
    int saved=total;
    taskYIELD();
    total=saved+1;
    vTaskDelay(1);
  }
  vTaskDelete(NULL);
}

void app_main(void) {
  xTaskCreatePinnedToCore(count,"left",4096,
                          NULL,1,NULL,0);
  xTaskCreatePinnedToCore(count,"right",4096,
                          NULL,1,NULL,1);
}
