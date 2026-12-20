// B86-PARTS: lamp,button
// TODO: Garde le bouton fonctionnel quand le Wi-Fi virtuel manque et retente la connexion lorsqu’il revient.
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>
#include "b86lab.h"
int evenements_locaux=0;
int dernier_appui=0;

void app_main(void) {
  gpio_set_direction(4,GPIO_MODE_OUTPUT);
  gpio_set_direction(5,GPIO_MODE_INPUT);
  gpio_set_pull_mode(5,GPIO_PULLUP_ONLY);
  for(int i=0;i<100;i=i+1) {
    int appuye=gpio_get_level(5)==0;
    if(appuye!=dernier_appui) {
      evenements_locaux=evenements_locaux+1;
      dernier_appui=appuye;
    }
    gpio_set_level(4,appuye);
    if(wifiStatus()!=3 && i%10==0) {
      // TODO
    }
    vTaskDelay(10);
  }
}
