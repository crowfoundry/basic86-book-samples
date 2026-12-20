// B86-PARTS:
// B86-CIRCUIT: basic
// TODO: Starte zwei Zähl-Tasks, die jeweils zehn zur gemeinsamen Summe addieren. Verwende denselben Mutex um beide Änderungen, damit das Endergebnis 20 ist.
#include <stdio.h>
#include <stdbool.h>
int gesamt=0;
void zaehlen(void *argument){
  for(int i=0;i<10;i=i+1){
    int gespeichert=gesamt;
    taskYIELD();
    gesamt=gespeichert+1;
    vTaskDelay(1);
  }
  vTaskDelete(NULL);
}

void app_main(void) {
  xTaskCreatePinnedToCore(zaehlen,"links",4096,
                          NULL,1,NULL,0);
  xTaskCreatePinnedToCore(zaehlen,"rechts",4096,
                          NULL,1,NULL,1);
}
