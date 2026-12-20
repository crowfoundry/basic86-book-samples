// B86-PARTS:
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>
QueueHandle_t letture;
void produci(void *argomento){
  int valore=42;
  int *parcel=&valore;
  xQueueSend(letture,&parcel,0);
  valore=99;
  vTaskDelete(NULL);
}
void consuma(void *argomento){
  int valore=0;
  if(xQueueReceive(letture,&valore,100)){
    printf("%d\n",valore);
  }
  vTaskDelete(NULL);
}

void app_main(void) {
  letture=xQueueCreate(2,sizeof(int));
  xTaskCreatePinnedToCore(produci,"misura",4096,
                          NULL,2,NULL,0);
  xTaskCreatePinnedToCore(consuma,"schermo",4096,
                          NULL,1,NULL,1);
}
