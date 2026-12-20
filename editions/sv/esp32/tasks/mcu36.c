// B86-PARTS:
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>
QueueHandle_t matningar;
void producera(void *argument){
  int varde=42;
  int *parcel=&varde;
  xQueueSend(matningar,&parcel,0);
  varde=99;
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
