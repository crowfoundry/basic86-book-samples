// B86-PARTS:
// TODO: Izveido rindu veseliem skaitļiem. No viena uzdevuma nosūti 42, otrā saņem un izdrukā 42.
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>
QueueHandle_t merijumi;
void razot(void *arguments){
  int vertiba=0;
  xQueueSend(merijumi,&vertiba,0);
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
