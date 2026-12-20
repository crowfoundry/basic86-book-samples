// B86-PARTS: lamp
// TODO: Skapa en uppgift som sätter GPIO4 till HIGH, väntar mellan varven och avslutar sig när den är klar. Leta efter den under Uppgifter och kärnor.
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>
void arbetare(void *argument){
  for(int i=0;i<5;i=i+1){
    gpio_set_level(4,0);
    vTaskDelay(20);
  }
  vTaskDelete(NULL);
}

void app_main(void) {
  gpio_set_direction(4,GPIO_MODE_OUTPUT);
  xTaskCreatePinnedToCore(arbetare,"arbetare",4096,
                          NULL,1,NULL,0);
}
