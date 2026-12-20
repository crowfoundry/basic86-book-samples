// B86-PARTS:
// TODO: Conserva tutti i venti incrementi anche quando cambia l’ordine di esecuzione dei task.
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>
SemaphoreHandle_t protezione;
int totale=0;
void conteggio(void *argomento){
  for(int i=0;i<10;i=i+1){
    if(xSemaphoreTake(protezione,100)){
      totale=totale;
      xSemaphoreGive(protezione);
    }
    vTaskDelay(1);
  }
  vTaskDelete(NULL);
}

void app_main(void) {
  protezione=xSemaphoreCreateMutex();
  xTaskCreatePinnedToCore(conteggio,"sinistra",4096,
                          NULL,1,NULL,0);
  xTaskCreatePinnedToCore(conteggio,"destra",4096,
                          NULL,1,NULL,1);
}
