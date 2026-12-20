// B86-PARTS:
// TODO: Skapa en kö för heltal. Skicka 42 från en task, ta emot i en annan och skriv 42.
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>
QueueHandle_t matningar;
void producera(void *argument){
  int varde=0;
  xQueueSend(matningar,&varde,0);
  vTaskDelete(NULL);
}
void ta_emot(void *argument){
  int varde=0;
  if(xQueueReceive(matningar,&varde,100)){
    printf("%d\n",varde);
  }
  vTaskDelete(NULL);
}

void app_main(void) {
  matningar=xQueueCreate(2,sizeof(int));
  xTaskCreatePinnedToCore(producera,"mätning",4096,
                          NULL,2,NULL,0);
  xTaskCreatePinnedToCore(ta_emot,"skärm",4096,
                          NULL,1,NULL,1);
}
