// B86-PARTS:
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>
#include "b86lab.h"
int apmeklejumi=0;

void app_main(void) {
  apmeklejumi=apmeklejumi+1;
  int starti=preferencesGet("boots",0)+1;
  preferencesPut("boots",starti);
  int celonis=esp_sleep_get_wakeup_cause();
  if(celonis==ESP_SLEEP_WAKEUP_TIMER) {
    puts("Taimera izraisīta pamošanās");
    printf("%d\n",preferencesGet("level",40));
    return;
  }
  preferencesPut("level",60);
  esp_sleep_enable_timer_wakeup(300000);
  esp_deep_sleep_start();
}
