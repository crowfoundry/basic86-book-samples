// B86-PARTS:
// TODO: Saglabā visus divdesmit palielinājumus arī dotajās izpildes secībās. Katrai veiksmīgai mutex iegūšanai jāatbilst tā atlaišanai.
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>
SemaphoreHandle_t sledzene;
int kopa=0;
void skaitit(void *arguments){
  for(int i=0;i<10;i=i+1){
    if(xSemaphoreTake(sledzene,100)){
      kopa=kopa;
      xSemaphoreGive(sledzene);
    }
    vTaskDelay(1);
  }
  vTaskDelete(NULL);
}

void app_main(void) {
  sledzene=xSemaphoreCreateMutex();
  xTaskCreatePinnedToCore(skaitit,"kreisā",4096,
                          NULL,1,NULL,0);
  xTaskCreatePinnedToCore(skaitit,"labā",4096,
                          NULL,1,NULL,1);
}
