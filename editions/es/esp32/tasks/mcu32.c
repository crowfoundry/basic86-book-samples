// B86-PARTS: lamp,sensor
// TODO: Acepta una medida válida de cero, detecta la ausencia del sensor y recupera la lectura cuando vuelva.
// B86-CIRCUIT: i2c
#include <stdio.h>
#include <stdbool.h>
#include "b86lab.h"
int valido=0;
int no_disponibles=0;

void app_main(void) {
  gpio_set_direction(4,GPIO_MODE_OUTPUT);
  for(int i=0;i<100;i=i+1) {
    int lectura=0;
    int resultado=i2cReadRegister(0x48,0,&lectura);
    if(resultado!=0 && lectura>=0 && lectura<=100) {
      gpio_set_level(4,lectura<30);
      puts("Válido");
      valido=valido+1;
    } else {
      gpio_set_level(4,0);
      puts("No disponible");
      no_disponibles=no_disponibles+1;
    }
    vTaskDelay(10);
  }
}
