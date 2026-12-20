// B86-PARTS:
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>
QueueHandle_t readings;
void produce(void *arg){
  int value=42;
  int *parcel=&value;
  xQueueSend(readings,&parcel,0);
  value=99;
  vTaskDelete(NULL);
}
void consume(void *arg){
  int value=0;
  if(xQueueReceive(readings,&value,100)){
    printf("%d\n",value);
  }
  vTaskDelete(NULL);
}

void app_main(void) {
  readings=xQueueCreate(2,sizeof(int));
  xTaskCreatePinnedToCore(produce,"sense",4096,
                          NULL,2,NULL,0);
  xTaskCreatePinnedToCore(consume,"display",4096,
                          NULL,1,NULL,1);
}
