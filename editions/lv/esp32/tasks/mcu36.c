// B86-PARTS:
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>
QueueHandle_t merijumi;
void razot(void *arguments){
  int vertiba=42;
  int *parcel=&vertiba;
  xQueueSend(merijumi,&parcel,0);
  vertiba=99;
  vTaskDelete(NULL);
}
void pateret(void *arguments){
  int vertiba=0;
  if(xQueueReceive(merijumi,&vertiba,100)){
    printf("%d\n",vertiba);
  }
  vTaskDelete(NULL);
}

void app_main(void) {
  merijumi=xQueueCreate(2,sizeof(int));
  xTaskCreatePinnedToCore(razot,"mērīšana",4096,
                          NULL,2,NULL,0);
  xTaskCreatePinnedToCore(pateret,"displejs",4096,
                          NULL,1,NULL,1);
}
