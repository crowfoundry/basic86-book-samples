// B86-PARTS:
// TODO: Create a queue for integers. Send the value 42 from one task, receive it in another and print 42.
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>
QueueHandle_t readings;
void produce(void *arg){
  int value=0;
  xQueueSend(readings,&value,0);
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
