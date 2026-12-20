// B86-PARTS: lamp,button
// TODO: Lass die LED dem Taster auch beim Ausfall und der Rückkehr des virtuellen WLANs folgen. Wiederhole Verbindungsversuche ohne lokale Eingaben zu blockieren. Der Haupttest enthält drei Tasterzustandswechsel.
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>
#include "b86lab.h"
int bedienereignisse=0;
int zuletzt_gedrueckt=0;

void app_main(void) {
  gpio_set_direction(4,GPIO_MODE_OUTPUT);
  gpio_set_direction(5,GPIO_MODE_INPUT);
  gpio_set_pull_mode(5,GPIO_PULLUP_ONLY);
  for(int i=0;i<100;i=i+1) {
    int gedrueckt=gpio_get_level(5)==0;
    if(gedrueckt!=zuletzt_gedrueckt) {
      bedienereignisse=bedienereignisse+1;
      zuletzt_gedrueckt=gedrueckt;
    }
    gpio_set_level(4,gedrueckt);
    if(wifiStatus()!=3 && i%10==0) {
      // TODO
    }
    vTaskDelay(10);
  }
}
