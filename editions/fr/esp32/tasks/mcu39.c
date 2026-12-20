// B86-PARTS: lamp,button
// TODO: Réveille le travailleur depuis l’interruption, puis vérifie le redémarrage après le blocage du scénario.
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>
#include "b86lab.h"
TaskHandle_t tache_travailleur;
int traites=0;
void sur_front(void) {
  vTaskNotifyGiveFromISR(tache_travailleur,NULL);
}
void travailleur(void *argument) {
  watchdogStart(100);
  for(;;) {
    if(gpio_get_level(7)) {
      while(gpio_get_level(7)) { }
    }
    if(ulTaskNotifyTake(pdTRUE,20)>0) {
      traites=traites;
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
    puts("Reprise après déclenchement");
  }
  xTaskCreatePinnedToCore(travailleur,"travailleur",
    4096,
                          NULL,1,&tache_travailleur,0);
  attachInterrupt(5,sur_front,FALLING);
}
