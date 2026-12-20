// B86-PARTS:
// TODO: Enregistre le réglage avant le sommeil et retrouve-le après le réveil par minuterie.
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>
#include "b86lab.h"
int visites=0;

void app_main(void) {
  visites=visites+1;
  int demarrages=preferencesGet("boots",0)+1;
  preferencesPut("boots",demarrages);
  int cause=esp_sleep_get_wakeup_cause();
  if(cause==ESP_SLEEP_WAKEUP_TIMER) {
    puts("Réveil par minuterie");
    printf("%d\n",preferencesGet("level",40));
    return;
  }
  preferencesPut("level",0);
  esp_sleep_enable_timer_wakeup(300000);
  esp_deep_sleep_start();
}
