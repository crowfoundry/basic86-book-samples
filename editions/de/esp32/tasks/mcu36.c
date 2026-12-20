// B86-PARTS:
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>
QueueHandle_t messungen;
void erzeugen(void *argument){
  int wert=42;
  int *parcel=&wert;
  xQueueSend(messungen,&parcel,0);
  wert=99;
  vTaskDelete(NULL);
}
void verbrauchen(void *argument){
  int wert=0;
  if(xQueueReceive(messungen,&wert,100)){
    printf("%d\n",wert);
  }
  vTaskDelete(NULL);
}

void app_main(void) {
  messungen=xQueueCreate(2,sizeof(int));
  xTaskCreatePinnedToCore(erzeugen,"messung",4096,
                          NULL,2,NULL,0);
  xTaskCreatePinnedToCore(verbrauchen,"anzeige",4096,
                          NULL,1,NULL,1);
}
