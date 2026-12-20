// B86-PARTS: lamp,button
// TODO: Lai diode seko pogai arī tad, kad virtuālais Wi-Fi pazūd un atgriežas. Atkārto pieslēgšanos, neapturot vietējo ievadi. Galvenajā pārbaudē ir trīs pogas stāvokļa maiņas.
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>
#include "b86lab.h"
int vietejie_notikumi=0;
int pedejais_nospiests=0;

void app_main(void) {
  gpio_set_direction(4,GPIO_MODE_OUTPUT);
  gpio_set_direction(5,GPIO_MODE_INPUT);
  gpio_set_pull_mode(5,GPIO_PULLUP_ONLY);
  for(int i=0;i<100;i=i+1) {
    int nospiests=gpio_get_level(5)==0;
    if(nospiests!=pedejais_nospiests) {
      vietejie_notikumi=vietejie_notikumi+1;
      pedejais_nospiests=nospiests;
    }
    gpio_set_level(4,nospiests);
    if(wifiStatus()!=3 && i%10==0) {
      // TODO
    }
    vTaskDelay(10);
  }
}
