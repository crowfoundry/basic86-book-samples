// B86-PARTS: lamp
// TODO: Erstelle eine Task, die GPIO4 HIGH setzt, zwischen kleinen Arbeiten wartet und sauber endet. Die Taskansicht muss ihre tatsächliche Erzeugung zeigen.
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>
void arbeiter(void *argument){
  for(int i=0;i<5;i=i+1){
    gpio_set_level(4,0);
    vTaskDelay(20);
  }
  vTaskDelete(NULL);
}

void app_main(void) {
  gpio_set_direction(4,GPIO_MODE_OUTPUT);
  xTaskCreatePinnedToCore(arbeiter,"arbeiter",4096,
                          NULL,1,NULL,0);
}
