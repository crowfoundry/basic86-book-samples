// B86-PARTS:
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
  preferencesPut("level",60);
  esp_sleep_enable_timer_wakeup(300000);
  esp_deep_sleep_start();
}
