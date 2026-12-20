// B86-PARTS: lamp,sensor
// TODO: Accepte une mesure valide de zéro, annonce l’absence du capteur et reprends la lecture à son retour.
// B86-CIRCUIT: i2c
#include <stdio.h>
#include <stdbool.h>
#include "b86lab.h"
int valide=0;
int indisponibles=0;

void app_main(void) {
  gpio_set_direction(4,GPIO_MODE_OUTPUT);
  for(int i=0;i<100;i=i+1) {
    int mesure=0;
    int resultat=i2cReadRegister(0x48,0,&mesure);
    if(resultat!=0 && mesure>=0 && mesure<=100) {
      gpio_set_level(4,mesure<30);
      puts("Valide");
      valide=valide+1;
    } else {
      gpio_set_level(4,0);
      puts("Indisponible");
      indisponibles=indisponibles+1;
    }
    vTaskDelay(10);
  }
}
