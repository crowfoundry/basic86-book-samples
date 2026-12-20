// B86-PARTS:
// B86-CIRCUIT: basic
// TODO: Proteggi la modifica del contatore condiviso con la stessa regola in entrambi i task.
#include <stdio.h>
#include <stdbool.h>
int totale=0;
void conteggio(void *argomento){
  for(int i=0;i<10;i=i+1){
    int saved=totale;
    taskYIELD();
    totale=saved+1;
    vTaskDelay(1);
  }
  vTaskDelete(NULL);
}

void app_main(void) {
  xTaskCreatePinnedToCore(conteggio,"sinistra",4096,
                          NULL,1,NULL,0);
  xTaskCreatePinnedToCore(conteggio,"destra",4096,
                          NULL,1,NULL,1);
}
