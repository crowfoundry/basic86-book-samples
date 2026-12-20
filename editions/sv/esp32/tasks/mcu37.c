// B86-PARTS:
// B86-CIRCUIT: basic
// TODO: Låt två uppgifter öka samma räknare tio gånger var. Använd samma mutex runt ändringarna så att slutvärdet blir 20.
#include <stdio.h>
#include <stdbool.h>
int summa=0;
void raknare(void *argument){
  for(int i=0;i<10;i=i+1){
    int saved=summa;
    taskYIELD();
    summa=saved+1;
    vTaskDelay(1);
  }
  vTaskDelete(NULL);
}

void app_main(void) {
  xTaskCreatePinnedToCore(raknare,"vänster",4096,
                          NULL,1,NULL,0);
  xTaskCreatePinnedToCore(raknare,"höger",4096,
                          NULL,1,NULL,1);
}
