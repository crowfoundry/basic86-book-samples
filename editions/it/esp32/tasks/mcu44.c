// B86-PARTS:
// TODO: Salva l’impostazione prima del sonno e recuperala dopo il risveglio tramite timer.
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>
#include "b86lab.h"
int visite=0;

void app_main(void) {
  visite=visite+1;
  int avvii=preferencesGet("boots",0)+1;
  preferencesPut("boots",avvii);
  int causa=esp_sleep_get_wakeup_cause();
  if(causa==ESP_SLEEP_WAKEUP_TIMER) {
    puts("Risveglio timer");
    printf("%d\n",preferencesGet("level",40));
    return;
  }
  preferencesPut("level",0);
  esp_sleep_enable_timer_wakeup(300000);
  esp_deep_sleep_start();
}
