// B86-PARTS:
// B86-CIRCUIT: basic
// TODO: Protège la modification du compteur partagé avec la même règle dans les deux tâches.
#include <stdio.h>
#include <stdbool.h>
int total=0;
void compteur(void *argument){
  for(int i=0;i<10;i=i+1){
    int sauvegarde=total;
    taskYIELD();
    total=sauvegarde+1;
    vTaskDelay(1);
  }
  vTaskDelete(NULL);
}

void app_main(void) {
  xTaskCreatePinnedToCore(compteur,"gauche",4096,
                          NULL,1,NULL,0);
  xTaskCreatePinnedToCore(compteur,"droite",4096,
                          NULL,1,NULL,1);
}
