// B86-PARTS:
// B86-CIRCUIT: basic
// TODO: Palaid divus skaitīšanas uzdevumus, kuri katrs pieskaita desmit kopīgajai summai. Ap kopīgo izmaiņu lieto vienu un to pašu mutex, lai beigās iegūtu 20.
#include <stdio.h>
#include <stdbool.h>
int kopa=0;
void skaitit(void *arguments){
  for(int i=0;i<10;i=i+1){
    int saglabats=kopa;
    taskYIELD();
    kopa=saglabats+1;
    vTaskDelay(1);
  }
  vTaskDelete(NULL);
}

void app_main(void) {
  xTaskCreatePinnedToCore(skaitit,"kreisā",4096,
                          NULL,1,NULL,0);
  xTaskCreatePinnedToCore(skaitit,"labā",4096,
                          NULL,1,NULL,1);
}
