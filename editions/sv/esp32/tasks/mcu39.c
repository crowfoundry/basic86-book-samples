// B86-PARTS: lamp,button
// TODO: Notifiera arbetstasken genom knappavbrott. Normala testet ger två tryck, så behandlat antal ska bli 2. Det separata stopptestet ska ge vakthundsomstart och återhämtningsmeddelande.
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>
#include "b86lab.h"
TaskHandle_t arbetarhandtag;
int behandlade=0;
void vid_flank(void) {
  vTaskNotifyGiveFromISR(arbetarhandtag,NULL);
}
void arbetare(void *argument) {
  watchdogStart(100);
  for(;;) {
    if(gpio_get_level(7)) {
      while(gpio_get_level(7)) { }
    }
    if(ulTaskNotifyTake(pdTRUE,20)>0) {
      behandlade=behandlade;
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
    puts("Återhämtning efter watchdog-omstart");
  }
  xTaskCreatePinnedToCore(arbetare,"arbetare",4096,
                          NULL,1,&arbetarhandtag,0);
  attachInterrupt(5,vid_flank,FALLING);
}
