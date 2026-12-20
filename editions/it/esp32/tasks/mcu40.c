// B86-PARTS: lamp,button
// TODO: Mantieni utile il pulsante senza Wi-Fi virtuale e ritenta la connessione quando ritorna.
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>
#include "b86lab.h"
int eventi_locali=0;
int ultimo_premuto=0;

void app_main(void) {
  gpio_set_direction(4,GPIO_MODE_OUTPUT);
  gpio_set_direction(5,GPIO_MODE_INPUT);
  gpio_set_pull_mode(5,GPIO_PULLUP_ONLY);
  for(int i=0;i<100;i=i+1) {
    int premuto=gpio_get_level(5)==0;
    if(premuto!=ultimo_premuto) {
      eventi_locali=eventi_locali+1;
      ultimo_premuto=premuto;
    }
    gpio_set_level(4,premuto);
    if(wifiStatus()!=3 && i%10==0) {
      // TODO
    }
    vTaskDelay(10);
  }
}
