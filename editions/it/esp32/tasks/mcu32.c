// B86-PARTS: lamp,sensor
// TODO: Accetta una misura valida di zero, rileva il sensore assente e riprendi la lettura quando ritorna.
// B86-CIRCUIT: i2c
#include <stdio.h>
#include <stdbool.h>
#include "b86lab.h"
int valido=0;
int non_disponibile=0;

void app_main(void) {
  gpio_set_direction(4,GPIO_MODE_OUTPUT);
  for(int i=0;i<100;i=i+1) {
    int lettura=0;
    int status=i2cReadRegister(0x48,0,&lettura);
    if(status!=0 && lettura>=0 && lettura<=100) {
      gpio_set_level(4,lettura<30);
      puts("Valido");
      valido=valido+1;
    } else {
      gpio_set_level(4,0);
      puts("Non disponibile");
      non_disponibile=non_disponibile+1;
    }
    vTaskDelay(10);
  }
}
