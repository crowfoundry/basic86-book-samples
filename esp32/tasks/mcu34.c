// B86-PARTS: lamp
// TODO: Create a worker task that sets GPIO4 HIGH, waits between its small jobs and finishes cleanly. The task view must show that the worker was actually created.
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>
void worker(void *arg){
  for(int i=0;i<5;i=i+1){
    gpio_set_level(4,0);
    vTaskDelay(20);
  }
  vTaskDelete(NULL);
}

void app_main(void) {
  gpio_set_direction(4,GPIO_MODE_OUTPUT);
  xTaskCreatePinnedToCore(worker,"worker",4096,
                          NULL,1,NULL,0);
}
