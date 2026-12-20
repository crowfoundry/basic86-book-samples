// B86-PARTS:
// TODO: Spara level 60, gå i djupsömn och vakna med timer. Skriv uppvakningsmeddelandet och 60. Sparat startantal blir 2 medan den vanliga besöksräknaren börjar om på 1.
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>
#include "b86lab.h"
int besok=0;

void app_main(void) {
  besok=besok+1;
  int starter=preferencesGet("boots",0)+1;
  preferencesPut("boots",starter);
  int orsak=esp_sleep_get_wakeup_cause();
  if(orsak==ESP_SLEEP_WAKEUP_TIMER) {
    puts("Timerväckning");
    printf("%d\n",preferencesGet("level",40));
    return;
  }
  preferencesPut("level",0);
  esp_sleep_enable_timer_wakeup(300000);
  esp_deep_sleep_start();
}
