// B86-PARTS: lamp,button
// TODO: Ar pogas pārtraukumiem paziņo darītāja uzdevumam. Parastā pārbaude dod divus nospiedienus, tāpēc apstrādāto skaitam jābūt 2. Atsevišķajā iestrēgšanas pārbaudē jānotiek uzraudzības taimera restartēšanai un atkopšanās ziņai.
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>
#include "b86lab.h"
TaskHandle_t daritaja_id;
int apstradats=0;
void apstradat_frontu(void) {
  vTaskNotifyGiveFromISR(daritaja_id,NULL);
}
void daritajs(void *arguments) {
  watchdogStart(100);
  for(;;) {
    if(gpio_get_level(7)) {
      while(gpio_get_level(7)) { }
    }
    if(ulTaskNotifyTake(pdTRUE,20)>0) {
      apstradats=apstradats;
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
    puts("Atkopšanās pēc uzraudzības taimera");
  }
  xTaskCreatePinnedToCore(daritajs,"darītājs",4096,
                          NULL,1,&daritaja_id,0);
  attachInterrupt(5,apstradat_frontu,FALLING);
}
