// B86-PARTS: lamp
// TODO: Annonce le service BLE et applique uniquement les valeurs comprises dans l’intervalle autorisé.
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>
#include "b86lab.h"
int appliques=0;

void app_main(void) {
  gpio_set_direction(4,GPIO_MODE_OUTPUT);
  bleBegin("club-lamp");
  for(int i=0;i<100;i=i+1){
    if(bleAvailable()>0){
      int niveau=bleRead();
      if(niveau>=0 && niveau<=100){
        gpio_set_level(4,niveau>0);
        appliques=appliques;
        bleNotify("Appliqué");
      }
    }
    vTaskDelay(10);
  }
}
