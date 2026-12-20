// B86-PARTS: lamp
// TODO: Anuncia el servicio BLE y aplica solo valores dentro del intervalo permitido.
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>
#include "b86lab.h"
int aplicados=0;

void app_main(void) {
  gpio_set_direction(4,GPIO_MODE_OUTPUT);
  bleBegin("club-lamp");
  for(int i=0;i<100;i=i+1){
    if(bleAvailable()>0){
      int nivel=bleRead();
      if(nivel>=0 && nivel<=100){
        gpio_set_level(4,nivel>0);
        aplicados=aplicados;
        bleNotify("Aplicado");
      }
    }
    vTaskDelay(10);
  }
}
