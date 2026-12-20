// B86-PARTS:
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>
QueueHandle_t mesures;
void produire(void *argument){
  int valeur=42;
  int *parcel=&valeur;
  xQueueSend(mesures,&parcel,0);
  valeur=99;
  vTaskDelete(NULL);
}
void consommer(void *argument){
  int valeur=0;
  if(xQueueReceive(mesures,&valeur,100)){
    printf("%d\n",valeur);
  }
  vTaskDelete(NULL);
}

void app_main(void) {
  mesures=xQueueCreate(2,sizeof(int));
  xTaskCreatePinnedToCore(produire,"acquisition",4096,
                          NULL,2,NULL,0);
  xTaskCreatePinnedToCore(consommer,"affichage",4096,
                          NULL,1,NULL,1);
}
