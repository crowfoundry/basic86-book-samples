// B86-PARTS:
// TODO: Conserva los veinte incrementos aunque cambie el orden de ejecución de las dos tareas.
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>
SemaphoreHandle_t candado;
int total=0;
void contador(void *argumento){
  for(int i=0;i<10;i=i+1){
    if(xSemaphoreTake(candado,100)){
      total=total;
      xSemaphoreGive(candado);
    }
    vTaskDelay(1);
  }
  vTaskDelete(NULL);
}

void app_main(void) {
  candado=xSemaphoreCreateMutex();
  xTaskCreatePinnedToCore(contador,"izquierda",4096,
                          NULL,1,NULL,0);
  xTaskCreatePinnedToCore(contador,"derecha",4096,
                          NULL,1,NULL,1);
}
