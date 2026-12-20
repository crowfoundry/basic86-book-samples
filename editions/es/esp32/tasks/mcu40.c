// B86-PARTS: lamp,button
// TODO: Mantén útil el botón sin Wi-Fi virtual y vuelve a intentar la conexión cuando regrese.
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>
#include "b86lab.h"
int eventos_locales=0;
int ultimo_pulsado=0;

void app_main(void) {
  gpio_set_direction(4,GPIO_MODE_OUTPUT);
  gpio_set_direction(5,GPIO_MODE_INPUT);
  gpio_set_pull_mode(5,GPIO_PULLUP_ONLY);
  for(int i=0;i<100;i=i+1) {
    int pulsado=gpio_get_level(5)==0;
    if(pulsado!=ultimo_pulsado) {
      eventos_locales=eventos_locales+1;
      ultimo_pulsado=pulsado;
    }
    gpio_set_level(4,pulsado);
    if(wifiStatus()!=3 && i%10==0) {
      // TODO
    }
    vTaskDelay(10);
  }
}
