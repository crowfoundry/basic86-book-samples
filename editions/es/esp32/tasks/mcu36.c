// B86-PARTS:
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>
QueueHandle_t lecturas;
void producir(void *argumento){
  int valor=42;
  int *parcel=&valor;
  xQueueSend(lecturas,&parcel,0);
  valor=99;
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
