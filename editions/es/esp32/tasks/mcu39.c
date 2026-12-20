// B86-PARTS: lamp,button
// TODO: Despierta al trabajador desde la interrupción y verifica el reinicio tras el bloqueo del escenario.
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>
#include "b86lab.h"
TaskHandle_t tarea_trabajador;
int procesados=0;
void al_flanco(void) {
  vTaskNotifyGiveFromISR(tarea_trabajador,NULL);
}
void trabajador(void *argumento) {
  watchdogStart(100);
  for(;;) {
    if(gpio_get_level(7)) {
      while(gpio_get_level(7)) { }
    }
    if(ulTaskNotifyTake(pdTRUE,20)>0) {
      procesados=procesados;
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
    puts("Recuperación tras reinicio de vigilancia");
  }
  xTaskCreatePinnedToCore(trabajador,"trabajador",4096,
                          NULL,1,&tarea_trabajador,0);
  attachInterrupt(5,al_flanco,FALLING);
}
