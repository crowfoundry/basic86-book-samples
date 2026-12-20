// B86-PARTS: lamp,button
// TODO: Sveglia il lavoratore dall’interrupt e verifica il riavvio dopo il blocco dello scenario.
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>
#include "b86lab.h"
TaskHandle_t handle_lavoratore;
int elaborati=0;
void al_fronte(void) {
  vTaskNotifyGiveFromISR(handle_lavoratore,NULL);
}
void lavoratore(void *argomento) {
  watchdogStart(100);
  for(;;) {
    if(gpio_get_level(7)) {
      while(gpio_get_level(7)) { }
    }
    if(ulTaskNotifyTake(pdTRUE,20)>0) {
      elaborati=elaborati;
      gpio_set_level(4,1);
    }
    watchdogFeed();
    vTaskDelay(5);
  }
}

void app_main(void) {
  gpio_set_direction(4,GPIO_MODE_OUTPUT);
  gpio_set_direction(5,GPIO_MODE_INPUT);
  gpio_set_pull_mode(5,GPIO_PULLUP_ONLY);
  gpio_set_direction(7,GPIO_MODE_INPUT);
  if(esp_reset_reason()==ESP_RST_TASK_WDT) {
    preferencesPut("recovered",1);
    puts("Ripresa dopo intervento del watchdog");
  }
  xTaskCreatePinnedToCore(lavoratore,"lavoratore",4096,
                          NULL,1,&handle_lavoratore,0);
  attachInterrupt(5,al_fronte,FALLING);
}
