// B86-PARTS:
// B86-CIRCUIT: basic
// TODO: Protege la modificación del contador compartido con la misma regla en ambas tareas.
#include <stdio.h>
#include <stdbool.h>
int total=0;
void contador(void *argumento){
  for(int i=0;i<10;i=i+1){
    int guardado=total;
    taskYIELD();
    total=guardado+1;
    vTaskDelay(1);
  }
  vTaskDelete(NULL);
}

void app_main(void) {
  xTaskCreatePinnedToCore(contador,"izquierda",4096,
                          NULL,1,NULL,0);
  xTaskCreatePinnedToCore(contador,"derecha",4096,
                          NULL,1,NULL,1);
}
