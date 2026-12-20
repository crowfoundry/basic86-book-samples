// B86-PARTS:
// TODO: Erstelle eine Queue für Ganzzahlen. Sende 42 aus einer Task, empfange den Wert in einer anderen und gib 42 aus.
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>
QueueHandle_t messungen;
void erzeugen(void *argument){
  int wert=0;
  xQueueSend(messungen,&wert,0);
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
