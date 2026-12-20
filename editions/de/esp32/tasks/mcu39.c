// B86-PARTS: lamp,button
// TODO: Benachrichtige die Arbeitstask durch Taster-Interrupts. Im normalen Test müssen zwei Drücke verarbeitet werden. Der getrennte Stillstandstest muss Watchdog-Neustart und Wiederherstellungsmeldung auslösen.
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>
#include "b86lab.h"
TaskHandle_t arbeits_handle;
int verarbeitet=0;
void bei_flanke(void) {
  vTaskNotifyGiveFromISR(arbeits_handle,NULL);
}
void arbeiter(void *argument) {
  watchdogStart(100);
  for(;;) {
    if(gpio_get_level(7)) {
      while(gpio_get_level(7)) { }
    }
    if(ulTaskNotifyTake(pdTRUE,20)>0) {
      verarbeitet=verarbeitet;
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
    puts("Watchdog-Wiederanlauf");
  }
  xTaskCreatePinnedToCore(arbeiter,"arbeiter",4096,
                          NULL,1,&arbeits_handle,0);
  attachInterrupt(5,bei_flanke,FALLING);
}
