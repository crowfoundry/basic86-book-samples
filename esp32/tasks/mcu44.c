// B86-PARTS:
// TODO: Save level 60, enter deep sleep and wake by timer. Print Timer wake and 60. The saved boots count becomes 2 while the ordinary visits variable restarts at 1.
// B86-CIRCUIT: basic
#include <stdio.h>
#include <stdbool.h>
#include "b86lab.h"
int visits=0;

void app_main(void) {
  visits=visits+1;
  int boots=preferencesGet("boots",0)+1;
  preferencesPut("boots",boots);
  int cause=esp_sleep_get_wakeup_cause();
  if(cause==ESP_SLEEP_WAKEUP_TIMER) {
    puts("Timer wake");
    printf("%d\n",preferencesGet("level",40));
    return;
  }
  preferencesPut("level",0);
  esp_sleep_enable_timer_wakeup(300000);
  esp_deep_sleep_start();
}
