// B86-PARTS:
// TODO: Envoie une copie d’un entier dans la file et affiche la valeur reçue.
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>
QueueHandle_t mesures;
void produire(void *argument){
  int valeur=0;
  xQueueSend(mesures,&valeur,0);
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
