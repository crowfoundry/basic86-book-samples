// B86-PARTS:
// TODO: Envía una copia de un entero a la cola y muestra el valor recibido.
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>
QueueHandle_t lecturas;
void producir(void *argumento){
  int valor=0;
  xQueueSend(lecturas,&valor,0);
  vTaskDelete(NULL);
}
void consumir(void *argumento){
  int valor=0;
  if(xQueueReceive(lecturas,&valor,100)){
    printf("%d\n",valor);
  }
  vTaskDelete(NULL);
}

void app_main(void) {
  lecturas=xQueueCreate(2,sizeof(int));
  xTaskCreatePinnedToCore(producir,"muestreo",4096,
                          NULL,2,NULL,0);
  xTaskCreatePinnedToCore(consumir,"pantalla",4096,
                          NULL,1,NULL,1);
}
