// B86-PARTS: lamp,sensor
// TODO: Läs I²C-sensorn upprepade gånger. Rapportera Giltig vid lyckad mätning inom intervallet och Saknas när enheten saknas. Använd nya mätningar igen efter återkomsten.
// B86-CIRCUIT: i2c
#include <stdio.h>
#include <stdbool.h>
#include "b86lab.h"
int giltig=0;
int saknas=0;

void app_main(void) {
  gpio_set_direction(4,GPIO_MODE_OUTPUT);
  for(int i=0;i<100;i=i+1) {
    int matvarde=0;
    int status=i2cReadRegister(0x48,0,&matvarde);
    if(status!=0 && matvarde>=0 && matvarde<=100) {
      gpio_set_level(4,matvarde<30);
      puts("Giltig");
      giltig=giltig+1;
    } else {
      gpio_set_level(4,0);
      puts("Saknas");
      saknas=saknas+1;
    }
    vTaskDelay(10);
  }
}
