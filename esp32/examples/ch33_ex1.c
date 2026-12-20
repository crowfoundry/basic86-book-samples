// B86-PARTS: lamp,button
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>
#include "b86lab.h"
TaskHandle_t worker_handle;
int processed=0;
void on_edge(void) {
  vTaskNotifyGiveFromISR(worker_handle,NULL);
}
void worker(void *arg) {
  watchdogStart(100);
  for(;;) {
    if(gpio_get_level(7)) {
      while(gpio_get_level(7)) { }
    }
    if(ulTaskNotifyTake(pdTRUE,20)>0) {
      processed=processed+1;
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
    puts("Watchdog recovery");
  }
  xTaskCreatePinnedToCore(worker,"worker",4096,
                          NULL,1,&worker_handle,0);
  attachInterrupt(5,on_edge,FALLING);
}
