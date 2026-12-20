// B86-PARTS:
// TODO: Speichere level 60, gehe in Deep Sleep und wache per Timer auf. Gib die Aufwachmeldung und 60 aus. Der gespeicherte Startzähler wird 2, der normale Besuchszähler beginnt wieder bei 1.
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>
#include "b86lab.h"
int besuche=0;

void app_main(void) {
  besuche=besuche+1;
  int starts=preferencesGet("boots",0)+1;
  preferencesPut("boots",starts);
  int ursache=esp_sleep_get_wakeup_cause();
  if(ursache==ESP_SLEEP_WAKEUP_TIMER) {
    puts("Aufwachen durch Timer");
    printf("%d\n",preferencesGet("level",40));
    return;
  }
  preferencesPut("level",0);
  esp_sleep_enable_timer_wakeup(300000);
  esp_deep_sleep_start();
}
